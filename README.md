# DysDiTect## 📌 Current Project Status

### ✅ Completed Modules
**Handwriting Modality**
- Handwriting image preprocessing (grayscale, denoising, normalization)
- Handcrafted feature extraction (motor, spatial, texture features)
- CNN-based handwriting embeddings
- Feature normalization and direction-aware scoring
- Conversion of handwriting features into dyslexia-based evidence scores (0–1 scale)

**Eye-Tracking Modality**
- Eye-tracking data preprocessing
- Feature extraction (fixations, saccades, regressions, gaze stability)
- Feature normalization
- Conversion of eye-tracking features into dyslexia-based evidence scores (0–1 scale)

### 🧠 Current System Capability
- Generates **interpretable dyslexia evidence scores** independently for:
  - Handwriting
  - Eye-tracking
- Raw features are abstracted into clinically meaningful severity indicators
- System is ready for **modality fusion and severity-level classification**

### 🚧 In Progress / Next Steps
- Modality score validation and evaluation
- Multimodal fusion (score-level / meta-classifier)
- Severity band classification
- Gamified intervention mapping
- Backend API and frontend dashboard integration
