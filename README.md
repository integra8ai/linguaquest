# Linguaquest – AI Multimodal Travel & Culture Companion

## Project Overview

Linguaquest is an innovative web application (mobile/desktop) designed to be an intelligent travel companion, addressing common challenges faced by travelers and expats such as language barriers, cultural misunderstandings, and document handling. Unlike existing translation apps, Linguaquest offers context-aware translation, multimodal input processing, and personalized cultural insights.

## Real Problem It Solves

Travelers and expats frequently encounter difficulties with:

* **Language barriers:** Struggling to understand local languages on menus, signs, or in conversations.
* **Cultural misunderstandings:** Lacking context for appropriate greetings, customs, or social norms.
* **Document handling:** Difficulty interpreting foreign receipts, bills, or official documents.

Linguaquest aims to solve these pain points by providing a comprehensive AI-powered solution that goes beyond simple translation, offering a richer, more integrated experience.

## Key Features

1. **Camera Mode (LinguaLens):**
    * Snap a picture of a sign, menu, or document.
    * AI extracts text, translates it, and answers user-specific questions about the content (e.g., "Which one is vegetarian?").
2. **Voice Mode:**
    * Speak in your native language.
    * Receive instant translation (text-to-text and text-to-speech) in the target language, facilitating real-time conversations.
3. **Cultural Context Assistant:**
    * Ask questions about local customs, etiquette, or formal greetings (e.g., "How should I greet someone formally in Japan?").
    * AI provides context-aware answers and relevant cultural insights.
4. **Smart Expense Tracker:**
    * Scan restaurant receipts or bills.
    * AI extracts amounts using OCR and Document Question Answering.
    * Automatically logs expenses into your personalized history, with currency conversion.
5. **Offline Mode:**
    * Includes a small, on-device translation model for common phrases.
    * Ensures basic functionality even when internet connectivity is unavailable.

## Technical Architecture

### Architecture Flow

```mermaid
graph TD
    A[Linguaquest Mobile App] -->|API Calls| B(FastAPI Backend)
    B -->|Hugging Face API/Inference Endpoints| C(AI Services: Vision, NLP, Audio)
    C -->|Processed Data/Results| B
    B -->|Response| A
    A -->|Local Storage/Offline Mode| D[SQLite/On-device Model]
    B -->|Database Operations| E(Firebase/Firestore)
    B -->|External APIs| F(Google Maps, Currency Conversion)
```

### Tech Stack

* **Frontend (Mobile App):**
  * **Flutter:** Cross-platform framework for iOS and Android development.
  * **Flutter Packages:** `camera`, `speech_to_text`, `flutter_tts`, `provider`/`bloc` (for state management).
* **Backend (AI Services):**
  * **Python (FastAPI):** High-performance web framework for building APIs.
  * **Hugging Face Transformers:** Utilized for various AI tasks including:
    * Image-to-Text + Document Question Answering (Menu/sign/receipt understanding)
    * Translation (Text-to-Text + Text-to-Speech)
    * Audio-to-Text (Convert user speech to text)
    * Question Answering / Zero-Shot Classification (Cultural Q&A)
    * Summarization (Condense cultural info or travel guides)
  * **Scaling:** TorchServe or Hugging Face Inference Endpoints.
* **Database:**
  * **Firebase/Firestore:** For user profiles, travel logs, and expenses (cloud-based).
  * **Local SQLite:** For offline phrasebook and expenses (on-device).
* **Integration:**
  * **Google Maps API:** For local context (e.g., nearby restaurants).
  * **Currency Conversion API:** For expense tracking.
* **Deployment:**
  * **Backend:** AWS/GCP with Docker.
  * **App Distribution:** TestFlight (iOS) & Google Play Beta (Android).

## User Experience Examples

* **Tourist in Japan:** Snaps a photo of a restaurant menu. The app extracts text, translates it, and answers "Which one is vegetarian?" using Document QA.
* **Expat in Germany:** Uploads a receipt. The app extracts amounts, converts to the user’s currency, and logs the expense.
* **Traveler in Morocco:** Asks, "What’s the polite way to say thank you here?" The Cultural Assistant responds with the phrase and provides audio playback.
