# FileShare – Local File Server

A lightweight, self-hosted file-sharing application built with Python, HTML, CSS, and JavaScript.

FileShare allows users to upload files through a browser-based interface, generate shareable download links, and optionally expose the local server through a Cloudflare Tunnel.

Files are stored locally on the machine running the server.

## Features

### 1. Browser-Based File Upload

- Simple and responsive web interface.
- Drag-and-drop file upload.
- Browse and select files.
- File name and size preview.
- Upload progress indicator.
- Upload success and error notifications.
- Support for different file formats.

### 2. Local File Server

- Python-based HTTP server.
- Local file storage.
- Automatic uploads directory creation.
- File download functionality.
- Automatic filename conflict handling.
- Configurable server port.

### 3. Cloudflare Tunnel Integration

- Optional Cloudflare Quick Tunnel integration.
- Public HTTPS sharing URL.
- Automatic tunnel startup.
- Local network fallback when tunnel initialization fails.
- Share files without configuring router port forwarding.

Cloudflare Tunnel allows external users to access the local server while the tunnel is running.

### 4. Password-Protected File Access

- Password-protected download page.
- Direct file access through an authorized link.
- Password verification before downloading.
- Separate human-friendly and AI-oriented sharing links.

### 5. File Management

- Recent upload history during the browser session.
- Copy sharing links.
- Copy AI-compatible links.
- Delete uploaded files through the interface.
- Automatic filename conflict handling.

### 6. User Interface

- Responsive browser interface.
- File type icons.
- Upload progress visualization.
- Copy-to-clipboard functionality.
- Upload history.
- File preview information.

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | HTML5 |
| Styling | CSS3 |
| Client-side functionality | JavaScript |
| Backend | Python |
| HTTP server | Python HTTP Server |
| File handling | Python File I/O |
| Public access | Cloudflare Tunnel |
| Communication | HTTP / HTTPS |

## Project Structure

```text
FileShare-Local-Server/
│
├── FileUploader.html
├── server.py
├── README.md
├── LICENSE
├── .gitignore
│
├── uploads/
│
└── cloudflared.exe
```

The `uploads/` directory is generated automatically when the server starts.

The Cloudflare executable is downloaded automatically when required.

## Requirements

- Windows, Linux, or macOS.
- Python 3.12 or compatible version after updating the multipart upload implementation.
- Modern web browser.
- Internet connectivity for Cloudflare Tunnel functionality.
- Cloudflare Tunnel executable.

## Installation

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/FileShare-Local-Server.git
```

### Step 2: Navigate to the Project

```bash
cd FileShare-Local-Server
```

### Step 3: Configure the Application

Before starting the application:

- Configure a strong file access password.
- Store credentials outside publicly committed source code.
- Review the server binding configuration.
- Configure appropriate upload restrictions.

### Step 4: Start the Server

```bash
python server.py
```

### Step 5: Open the Application

Open your browser and navigate to:

```text
http://localhost:8765
```

Keep the terminal running while using the application.

## Usage

### Upload a File

1. Start the Python server.
2. Open the FileShare web interface.
3. Select a file or drag and drop it.
4. Click Upload File.
5. Wait for the upload to complete.

### Generate a Sharing Link

After a successful upload, the application generates:

- Human-friendly sharing link.
- AI-oriented direct access link.

Use the copy buttons to copy the generated links.

### Access Shared Files

Open the generated sharing link in a browser.

The application displays a password prompt before allowing file access.

### Delete Uploaded Files

Use the delete option in the upload history.

The application requests confirmation before deleting a file.

## Cloudflare Tunnel

FileShare supports Cloudflare Quick Tunnel integration.

When initialized successfully, the application generates a public HTTPS address.

This allows users outside the local network to access shared files while the server and tunnel are running.

If tunnel initialization fails, the application attempts to use a local network IP address instead.

**Important:** A public tunnel exposes your local file server to internet traffic. Authentication, upload restrictions and access controls must be implemented before using it with sensitive files.

## Configuration

The application currently uses the following configuration values:

| Parameter | Default |
|---|---|
| Server port | 8765 |
| Upload directory | uploads |
| Cloudflare integration | Enabled |
| File password | Configured in server.py |
| Public access | Cloudflare Tunnel |

Sensitive configuration values should be moved to environment variables or a separate configuration file excluded from Git.

## Security Considerations

Before deploying FileShare publicly, implement the following protections:

- Replace hardcoded credentials with environment-based configuration.
- Require authentication for upload operations.
- Avoid placing passwords in URL query parameters.
- Implement upload size restrictions.
- Implement rate limiting.
- Add CSRF protection.
- Restrict CORS to trusted origins.
- Sanitize filenames and HTML output.
- Add secure session management.
- Use secure password hashing.
- Restrict file access and deletion operations.
- Implement appropriate request timeouts.
- Avoid exposing sensitive server information.

Do not use the current implementation as a production internet-facing file-sharing service without addressing these security requirements.

## Privacy

Files are stored in the local uploads directory.

However, when Cloudflare Tunnel is enabled, the server becomes accessible through a public HTTPS endpoint.

Only share links with authorized recipients and avoid uploading confidential or sensitive information unless appropriate security controls are implemented.

## Limitations

- Requires the Python server to remain running.
- Sharing links stop working when the server or tunnel stops.
- Upload history is maintained in browser memory for the current session.
- No persistent user account management.
- No built-in multi-user access management.
- No comprehensive upload security scanning.
- Current multipart implementation requires updating for Python 3.13 and newer.

## Future Enhancements

- User authentication and role management.
- Secure upload authentication.
- File expiration and automatic cleanup.
- Configurable maximum upload size.
- Upload and download analytics.
- File encryption at rest.
- Download access logs.
- Password management interface.
- QR code generation for sharing links.
- Multiple file uploads.
- Docker support.
- Improved security and session management.

## License

This project is licensed under the MIT License.

See the [LICENSE](LICENSE) file for details.

## Disclaimer

This project is intended for educational purposes, personal file sharing, and authorized testing.

The application should be security-hardened before being exposed to public networks.

The author is not responsible for misuse or unauthorized access resulting from improper deployment or configuration.

## Author

Developed as a lightweight, self-hosted file-sharing solution using Python and web technologies.

Contributions, suggestions, and improvements are welcome.
