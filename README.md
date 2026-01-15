# 🥋 Hokinh Taekwondo Club Management System

## 📌 Overview
The Hokinh Taekwondo Club Management System is a **comprehensive digital transformation solution** designed for martial arts clubs. The project aims to replace traditional manual management methods with a **modern web-based platform**, integrating **Artificial Intelligence (AI)** to improve operational efficiency and user experience.

The system supports end-to-end management, including students, coaches, training schedules, attendance tracking, statistical reporting, and automated consultation through an AI chatbot. It is specifically tailored to the operational scale and teaching characteristics of Taekwondo clubs.

---

## 🏗 System Architecture
The project follows a **multi-module architecture**, managed using **Git Submodules**, allowing independent development, maintenance, and scalability of each component.

### 📦 Main Modules
- **backend**  
  Core business logic layer built with **Java Spring Boot**, responsible for data processing, security, and database interaction.

- **frontend**  
  Web user interface developed using **React**, applying a modern component-based architecture and optimized performance through Virtual DOM.

- **ai**  
  AI support module named **OrcaKnow**, developed in **Python**, integrated with **Google Gemini API** to provide automated consultation based on the club’s Knowledge Base.

---

## 🛠 Technologies Used
### Backend
- Java Spring Boot  
- Spring Data JPA / Hibernate  
- RESTful API  

### Frontend
- React (JavaScript)  
- Component-based architecture  

### Database
- MySQL  
- Centralized storage for users, classes, equipment, and articles  

### Artificial Intelligence
- Google Gemini API  
- OrcaKnow AI Chatbot  
- Knowledge training from PDF, Excel, and internal documents  

### Infrastructure & DevOps
- Docker  
- Nginx (Reverse Proxy)  
- Apache JMeter (Performance Testing)

---

## ✨ Key Features
The system is designed with **role-based access control**, ensuring usability for different user groups:

### 👤 Administrators & Managers
- Manage personnel, facilities, classes, and training equipment  
- Create and manage training sessions in bulk  
- Manage homepage content such as news and achievements  
- Train the AI chatbot by uploading knowledge documents  
- Monitor attendance statistics and teaching performance in real time  

### 🥋 Coaches (HLV/HDV)
- Check-in teaching sessions with geolocation verification  
- Record student attendance  
- Write and submit training session reports directly on the system  

### 👨‍👩‍👧 Students & Parents
- View schedules and timetables  
- Access coach evaluations and training feedback  

### 🌐 Visitors (Homepage)
- Browse club information, news, and achievements  
- Interact with the OrcaKnow AI assistant for automated consultation  

---

## 📊 Practical Impact
After deployment at **Hokinh Taekwondo Club**, the system delivered notable results:

- ⏱ **Time efficiency improvement**  
  Administrative processing time per session reduced from **15–20 minutes to 3–5 minutes**.

- 📂 **Complete data digitization**  
  Replaced scattered Word/Excel files with a centralized, transparent management system.

- 🚀 **Enhanced professionalism and user experience**  
  A modern, intuitive interface that improves the club’s professional image and helps attract new students.

---

## 📈 Testing & Evaluation
- Functional testing: JUnit, Mockito  
- Code coverage analysis: JaCoCo  
- Performance testing: Apache JMeter  
- Deployment & monitoring: Docker, Nginx  

---

## 📌 Notes
The system is designed with a strong focus on **scalability**, **maintainability**, and **real-world applicability**, making it suitable for martial arts clubs operating in practical teaching environments.

---

## 👥 Development Team
This project was developed by a student team with an academic-oriented approach combined with real-world deployment, aiming to deliver a sustainable and efficient management solution for Hokinh Taekwondo Club.

---

---

# 🥋 Hệ thống hỗ trợ quản lý Câu lạc bộ Taekwondo Hổ Kình

## 📌 Giới thiệu
Hệ thống hỗ trợ quản lý Câu lạc bộ Taekwondo Hổ Kình là một **giải pháp chuyển đổi số toàn diện** dành cho các câu lạc bộ võ thuật. Dự án được xây dựng nhằm thay thế các phương thức quản lý thủ công truyền thống bằng một **nền tảng web hiện đại**, tích hợp **trí tuệ nhân tạo (AI)** để nâng cao hiệu quả vận hành và trải nghiệm người dùng.

Hệ thống hỗ trợ quản lý xuyên suốt từ học viên, huấn luyện viên, lịch tập luyện cho đến báo cáo thống kê và tư vấn tự động, phù hợp với quy mô và đặc thù hoạt động của các câu lạc bộ võ thuật.

---

## 🏗 Kiến trúc hệ thống
Dự án được tổ chức theo mô hình **Multi-module**, sử dụng **Git Submodules** để quản lý các thành phần độc lập, giúp dễ dàng mở rộng, bảo trì và triển khai.

### 📦 Các module chính
- **backend**: Java Spring Boot – xử lý logic nghiệp vụ và dữ liệu  
- **frontend**: React – giao diện người dùng hiện đại  
- **ai**: OrcaKnow – chatbot AI tích hợp Gemini API  

---

## 📊 Hiệu quả triển khai
- Giảm thời gian quản lý buổi học từ **15–20 phút xuống còn 3–5 phút**  
- Số hóa hoàn toàn dữ liệu quản lý  
- Nâng cao trải nghiệm người dùng và hình ảnh chuyên nghiệp của câu lạc bộ  

---

## 📈 Kiểm thử & đánh giá
- Kiểm thử chức năng, độ bao phủ mã nguồn và hiệu năng hệ thống  
- Đảm bảo hệ thống ổn định và đáp ứng tốt nhu cầu thực tế của câu lạc bộ  

---

## 👥 Nhóm phát triển
Dự án được thực hiện bởi nhóm sinh viên với định hướng học thuật kết hợp thực tiễn, hướng tới một hệ thống quản lý bền vững cho Câu lạc bộ Taekwondo Hổ Kình.
