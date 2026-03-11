## Kế hoạch học tập FastAPI + OpenAI API (Mentor 1:1)

### Mục tiêu chung: Học tập, hiểu được khái niệm của FastAPI, làm dự án thực tế kết hợp OpenAI API.

### Lộ trình chi tiết:

- [x] **Bước 1: Khởi tạo và "Hello World" (Core concepts)**
  - Cài đặt môi trường ảo (Virtual Environment).
  - Cài đặt các thư viện cần thiết: `fastapi[standard]`, `openai`, `python-dotenv`.
  - Viết ứng dụng FastAPI cơ bản đầu tiên ([main.py](file:///d:/fastapi_openai/main.py)).
  - Chạy máy chủ `uvicorn` và truy cập thử nghiệm.

- [x] **Bước 2: Hiểu về Swagger UI và Tài liệu tự động**
  - Giải thích về `/docs` và khái niệm OpenAPI (không phải OpenAI).
  - Tại sao đây là tính năng "ăn tiền" của FastAPI.

- [x] **Bước 3: Tham số đường dẫn (Path Parameters) và Truy vấn (Query Parameters)**
  - Học cách truyền dữ liệu vào API thông qua URL.
  - Phân biệt Path Parameter và Query Parameter.

- [x] **Bước 4: Pydantic & Data Validation (Body Payload)**
  - Định nghĩa dữ liệu đầu vào (Request Body) bằng Pydantic `BaseModel`.
  - Kiểm tra tính hợp lệ của dữ liệu (Validation).

- [x] **Bước 5: Tích hợp trí tuệ nhân tạo (Google Gemini API)**
  - Quản lý API Key an toàn với `.env`.
  - Cấu hình Gemini Client.
  - Gửi request lên Gemini và nhận response trả về cho người dùng.

- [ ] **Bước 6: Cấu trúc dự án thực tế (Best Practices) - Tùy chọn**
  - Chia file: Router, Schema, Service, Config.
