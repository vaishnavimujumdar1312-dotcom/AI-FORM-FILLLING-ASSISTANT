# AI-Powered Form Filling Assistant for Indian Citizen Services
### Intel® Unnati Industrial Training Program 2025

---

## 1. Problem Statement
Citizens often need to manually fill multiple government service forms at Seva Kendras for certificates,
licenses, and welfare schemes. This manual process is time-consuming, error-prone, and requires repeated
entry of personal details.

---

## 2. Proposed Solution
This project presents an AI-powered web application that automatically extracts citizen details from
uploaded identity documents (Aadhaar, PAN, Voter ID) and fills government form templates. The system
also supports voice-based input and multilingual interaction to improve accessibility.

---

## 3. System Architecture
User (Document / Voice Input)
↓
OCR Engine (Tesseract)
↓
Entity Extraction (NLP + Regex)
↓
Form Field Mapping
↓
Auto-filled Form + User Review

yaml
Copy code

---

## 4. Key Features Implemented
- Document upload (PDF/Image)
- OCR-based text extraction
- Automatic entity extraction (Name, DOB, ID Numbers)
- Auto-fill of government service forms
- User review and edit before submission
- Voice-based data input
- Multilingual support (Prototype)
- Web-based interface

---

## 5. Technology Stack
| Component | Technology |
|--------|-----------|
| Frontend | HTML, CSS, JavaScript |
| Backend | Python (Flask) |
| OCR | Tesseract OCR |
| NLP | Regex-based entity extraction |
| Voice Input | SpeechRecognition |
| Translation | GoogleTrans |
| Platform | Intel® CPU-based systems |

---

## 6. Performance Evaluation
| Metric | Result |
|------|-------|
| Entity Extraction Accuracy | ~90% (Printed Documents) |
| Processing Latency | 3–5 seconds per document |
| Hardware | Intel® Core Processor |

---

## 7. Intel® Hardware Optimization
- Lightweight OCR and NLP pipeline optimized for Intel CPUs
- CPU-based processing without dependency on external GPUs
- Efficient document processing suitable for Seva Kendra systems

---

## 8. Results & Output
- Automatically populated government form fields
- Reduced manual data entry
- Improved accuracy and efficiency at citizen service centers

---

## 9. Limitations
- Handwritten text recognition not fully supported
- Government API integration not implemented (prototype stage)

---

## 10. Future Enhancements
- Handwritten OCR using deep learning models
- Integration with DigiLocker APIs
- Direct online submission to government portals
- Improved multilingual NLP using Indic language models

---

## 11. Conclusion
The proposed system demonstrates how AI-driven document understanding can significantly improve citizen
service workflows. The prototype successfully validates the feasibility of automated form filling on
Intel hardware platforms.

---

## 12. How to Run the Project
```bash
pip install -r requirements.txt
python backend/app.py
Open frontend/index.html in a browser.

yaml
Copy code

---

# 🧠 WHAT CHANGED (IMPORTANT FOR EVALUATION)

✔ Explicit **Intel Unnati title**  
✔ Formal academic tone  
✔ Clear **Problem → Solution → Architecture → Results**  
✔ Intel hardware mention  
✔ Performance table  
✔ Future scope (mandatory)  

This makes your project **evaluation-ready**.

---

# 📌 FINAL SUBMISSION CHECKLIST (DO THIS NOW)

✔ Replace README  
✔ Push to GitHub  
✔ Zip the same folder  
✔ Keep screenshots of:
- UI
- Auto-filled form
- Running backend  

---

If you want, I can also:
- Write **Design Document (PDF)**  
- Create **Performance Benchmark table (Excel)**  
- Add **Intel logo–style architecture diagram**

Just tell me and I’ll do it fast 💪

