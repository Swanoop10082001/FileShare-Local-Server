# 📁 FileShare – Local File Server

**Upload Locally. Share Globally. Stay in Control.**

FileShare is a Python-based local file-sharing application with a browser-based interface, password-protected file downloads, and Cloudflare Tunnel integration. It allows users to upload files from their browser and generate shareable links.

## ✨ Features

- **Browser-Based Upload:** Upload files using drag and drop or file selection.
- **Local File Storage:** Uploaded files are stored in the local `uploads` directory.
- **Cloudflare Tunnel:** Generate a public sharing URL through Cloudflare Tunnel.
- **Password-Protected Downloads:** Protect file downloads with password authentication.
- **File Management:** View recent uploads, copy sharing links, and delete files.
- **Upload Status:** Display upload progress and success or error messages.
- **Local Access:** Access the application through `http://localhost:8765`.

## 📸 Screenshots

### Server Startup

The Python server starts locally and establishes a Cloudflare Tunnel to generate a public sharing URL.

### Web Interface

The browser-based interface provides file selection, drag-and-drop uploads, and file-sharing functionality.

![FileShare Application – Server Console and Web Interface](Screenshot_1.png)

## 🛠️ Technology Stack

- **Frontend:** HTML, CSS, JavaScript
- **Backend:** Python
- **Server:** Python HTTP Server
- **File Transfer:** HTTP Multipart Upload
- **Public Access:** Cloudflare Tunnel

## 📂 Project Structure

```text
FileShare-Local-Server/
│
├── FileUploader.html
├── server.py
├── README.md
├── LICENSE
├── .gitignore
│
├── screenshots/
│   └── fileshare-demo.webp
│
└── uploads/
```

## ⚙️ Installation and Usage

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/FileShare-Local-Server.git
```

### 2. Navigate to the Project Directory

```bash
cd FileShare-Local-Server
```

### 3. Start the Server

```bash
python server.py
```

### 4. Open the Application

Open your browser and navigate to:

```text
http://localhost:8765
```

### 5. Share Files

1. Select a file or drag and drop it into the upload area.
2. Click **Upload File**.
3. Copy the generated sharing link.
4. Share the link with the intended recipient.

Keep the server running while files are being uploaded or downloaded.

## 🔐 Security Considerations

Before exposing this application to the public internet, address the following security considerations:

- Store authentication credentials securely using environment variables or a secrets manager.
- Avoid transmitting passwords through URL query parameters.
- Implement authentication and authorization for upload, download, and delete operations.
- Apply file size limits and validate uploaded file types.
- Implement rate limiting to prevent abuse.
- Restrict CORS to trusted origins.
- Escape user-controlled filenames and other output to prevent cross-site scripting (XSS).
- Use secure file handling and validate file paths.
- Review access controls before enabling public Cloudflare Tunnel access.

**Important:** This project should not be considered production-ready until the above security controls are implemented and tested.

## ⚠️ Compatibility

The current server implementation uses Python's `cgi` module for multipart form processing. This module was removed in Python 3.13. Update the multipart handling implementation before using Python 3.13 or newer.

## 📌 Requirements

- Python 3.x (use a version compatible with the current implementation).
- Windows, Linux, or macOS.
- Internet connectivity for Cloudflare Tunnel functionality.
- Cloudflare Tunnel executable (`cloudflared`), downloaded automatically by the current implementation when required.

## 📝 License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## 👨‍💻 Author

Developed as a lightweight, self-hosted file-sharing solution using Python and web technologies.

---

**FileShare – Simple file uploads and sharing from your own machine.**
---
**Upload Locally. Share Globally. Stay in Control.**
