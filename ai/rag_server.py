import os
import shutil
import time
from fastapi import FastAPI, HTTPException, File, UploadFile
from pydantic import BaseModel
from google import genai
from typing import List, Optional
from google.genai import types
from fastapi.middleware.cors import CORSMiddleware
from dotenv import load_dotenv
from datetime import datetime

load_dotenv()

STORE_NAME = os.getenv("STORE_NAME")
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://ai:8000", "http://spring:8088", "https://hokinhtaekwondo.vercel.app/"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class Question(BaseModel):
    question: str

@app.post("/ask")
def ask(q: Question):
    """Ask a question using RAG with uploaded files"""
    try:
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents=q.question,
            config=types.GenerateContentConfig(
                tools=[
                    types.Tool(
                        file_search=types.FileSearch(
                            file_search_store_names=[STORE_NAME]
                        )
                    )
                ]
            )
        )
        
        if not response.candidates or not response.candidates[0].grounding_metadata:
            return {
                "answer": "Xin lỗi, câu hỏi của bạn ngoài kiến thức hiện tại của tôi.",
                "grounding": False
            }

        return {
            "answer": response.text,
            "grounding": True
        }

    except genai.errors.ServerError as e:
        raise HTTPException(status_code=503, detail="Hệ thống đang quá tải, vui lòng thử lại sau.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Lỗi không xác định: {e}")


@app.get("/vector-store/files")
async def list_files():
    """List all uploaded files in the store"""
    try:
        file_stores = client.file_search_stores.list()
        files_list = []
        for file_store in file_stores:
            for file in client.file_search_stores.documents.list(parent=file_store.name):
                try:
                    file_size = f"{file.size_bytes / 1024 / 1024:.2f} MB" if file.size_bytes else "Unknown"
                    upload_date = file.create_time.isoformat() if file.create_time else None
                    file_type = file.display_name.split('.')[-1] if file.display_name and '.' in file.display_name else "unknown"
                    status = file.state.name if hasattr(file, 'state') else "UNKNOWN"
                    print("File: " + file.name)
                    print("Status: " + status)
                    files_list.append({
                        "id": file.name,
                        "name": file.display_name or file.name,
                        "size": file_size,
                        "upload_date": upload_date,
                        "type": file_type,
                        "status": status
                    })
                except Exception as e:
                    print(f"Error getting file details: {e}")
                    continue
                
        return files_list
        
    except Exception as e:
        print(f"Error listing files: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

# ...existing code...

@app.post("/vector-store/upload")
async def upload_file_to_vector_store(file: UploadFile = File(...)):
    """Upload file to the File Search Store (same as index_data.py)"""
    temp_path = None
    try:
        temp_path = f"/tmp/{file.filename}"
        with open(temp_path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)
        
        # Use upload_to_file_search_store - same as index_data.py
        operation = client.file_search_stores.upload_to_file_search_store(
            file=temp_path,
            file_search_store_name=STORE_NAME,
            config={"display_name": file.filename}
        )
        
        # Wait for upload to complete (with timeout)
        timeout = 4  # 4 seconds max
        elapsed = 0
        while not operation.done and elapsed < timeout:
            time.sleep(2)
            elapsed += 2
            try:
                operation = client.operations.get(operation)
            except TypeError:
                # If get() doesn't accept these params, just check done attribute
                pass
            except Exception as e:
                print(f"Error refreshing operation: {e}")
                break
        
        # Extract file ID from operation result
        file_id = operation.response.document_name
        if not operation.done:
            return {
                "success": True,
                "message": "File upload started, still processing",
                "file_id": file_id,
                "status": "STATE_PENDING"
            }
        
        return {
            "success": True,
            "message": "File uploaded and indexed in store",
            "file_id": file_id,
            "status": "STATE_ACTIVE"
        }
        
    except Exception as e:
        print(f"Error uploading file: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))
        
    finally:
        if temp_path and os.path.exists(temp_path):
            try:
                os.remove(temp_path)
            except Exception as cleanup_error:
                print(f"Error cleaning up temp file: {cleanup_error}")

# ...existing code...
# ...existing code...

@app.delete("/vector-store/files/{file_id:path}")
async def delete_file_from_vector_store(file_id: str):
    """Delete file from store with max 30s wait"""
    try:
        # Start delete operation
        operation = client.file_search_stores.documents.delete(
            name=file_id, 
            config={"force": True}
        )
        
        # Wait for delete to complete (max 30 seconds)
        timeout = 30
        elapsed = 0
        # If delete returns an operation object, poll until done
        if hasattr(operation, 'done'):
            print("hahah")
            while not operation.done and elapsed < timeout:
                time.sleep(2)
                elapsed += 2
                try:
                    operation = client.operations.get(operation)
                except TypeError:
                    # If get() doesn't accept these params, just check done attribute
                    pass
                except Exception as e:
                    print(f"Error refreshing operation: {e}")
                    break
            
            if not operation.done:
                return {
                    "success": True,
                    "message": "Delete started but still processing",
                    "status": "processing"
                }
        else:
            # Delete was synchronous, verify file is gone
            while elapsed < timeout:
                try:
                    # Try to get the file - if it fails, file is deleted
                    client.file_search_stores.documents.get(name=file_id)
                    # File still exists, wait
                    time.sleep(2)
                    elapsed += 2
                except Exception:
                    # File not found = successfully deleted
                    break
            
            # Final check
            if elapsed >= timeout:
                return {
                    "success": True,
                    "message": "Delete timeout - file may still be deleting",
                    "status": "processing"
                }
        
        return {
            "success": True,
            "message": "File deleted successfully",
            "status": "completed"
        }
        
    except Exception as e:
        print(f"Error deleting file: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))