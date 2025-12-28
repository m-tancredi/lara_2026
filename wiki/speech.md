# 🎤 speech.py - Speech Recognition e TTS

Modulo bonus per interazione vocale con Lara Croft.

---

## 📋 Dipendenze

```bash
pip install pyttsx3 SpeechRecognition pyaudio
```

| Libreria | Uso |
|----------|-----|
| `pyttsx3` | Text-to-Speech offline |
| `SpeechRecognition` | Speech-to-Text |
| `pyaudio` | Accesso al microfono |

---

## 📋 Inizializzazione

### Text-to-Speech

```python
import pyttsx3

tts = pyttsx3.init()
tts.setProperty('rate', 150)  # Velocità parlato

# Seleziona voce femminile inglese (Karen - Australia)
for voice in tts.getProperty('voices'):
    if 'karen' in voice.id.lower():
        tts.setProperty('voice', voice.id)
        break
```

**Voce selezionata**: Karen (Australian English) - voce femminile giovanile con pronuncia inglese chiara.

**Voci alternative testate**:
| Voce | Accento | Note |
|------|---------|------|
| Samantha | US English | Troppo americana |
| Daniel | UK English | Maschile |
| Shelley | UK English | Femminile ma matura |
| Karen | Australian | ✓ Giovanile, chiara |
| Flo | UK English | Alternativa |

---

### Speech Recognition

```python
import speech_recognition as sr

try:
    recognizer = sr.Recognizer()
    SR_AVAILABLE = True
except ImportError:
    SR_AVAILABLE = False
    recognizer = None
```

**Flag `SR_AVAILABLE`**: Indica se le dipendenze per il riconoscimento vocale sono installate.

---

## 📖 Funzioni

---

### `parla(testo)`

Fa "parlare" il sistema tramite TTS.

**Parametri**:
| Nome | Tipo | Descrizione |
|------|------|-------------|
| `testo` | `str` | Testo da pronunciare |

**Ritorna**: Nessuno

**Implementazione**:
```python
def parla(testo):
    tts.say(testo)
    tts.runAndWait()
```

**Comportamento**:
1. `tts.say()`: Aggiunge testo alla coda
2. `tts.runAndWait()`: Riproduce e attende completamento

**Esempio**:
```python
parla("I am Lara Croft.")
# → Riproduce audio "I am Lara Croft." con voce Karen
```

**Note**:
- Funzione **bloccante**: attende fine riproduzione
- Non richiede connessione internet (offline TTS)
- Volume controllato dalle impostazioni di sistema

---

### `ascolta()`

Acquisisce input vocale dall'utente.

**Parametri**: Nessuno  
**Ritorna**: `str` - Testo riconosciuto o digitato

**Implementazione**:
```python
def ascolta():
    if not SR_AVAILABLE:
        return input("👤 Type: ")
    try:
        with sr.Microphone() as source:
            print("🎤 Listening... (speak now)")
            recognizer.adjust_for_ambient_noise(source, duration=0.5)
            audio = recognizer.listen(source, timeout=5, phrase_time_limit=10)
        testo = recognizer.recognize_google(audio, language="en-US")
        print(f"👤 You said: {testo}")
        return testo
    except (AttributeError, sr.WaitTimeoutError, sr.UnknownValueError, sr.RequestError) as e:
        print(f"❌ {type(e).__name__}")
        return input("👤 Type instead: ")
```

---

**Flusso di esecuzione**:

```
┌──────────────────────────┐
│   SR_AVAILABLE = True?   │
└────────────┬─────────────┘
             │
     ┌───────┴───────┐
     │ False         │ True
     ▼               ▼
┌─────────┐   ┌─────────────────────┐
│ input() │   │ Open Microphone     │
└─────────┘   └──────────┬──────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │ adjust_for_ambient_ │
              │ noise (0.5s)        │
              └──────────┬──────────┘
                         │
                         ▼
              ┌─────────────────────┐
              │ listen()            │
              │ timeout=5s          │
              │ phrase_limit=10s    │
              └──────────┬──────────┘
                         │
                    ┌────┴────┐
                    │ Error?  │
                    └────┬────┘
              ┌──────────┴──────────┐
              │ Yes                 │ No
              ▼                     ▼
       ┌─────────┐         ┌─────────────────────┐
       │ input() │         │ recognize_google()  │
       │ fallback│         │ language="en-US"    │
       └─────────┘         └──────────┬──────────┘
                                      │
                                      ▼
                           ┌─────────────────────┐
                           │ return testo        │
                           └─────────────────────┘
```

---

**Parametri microfono**:

| Parametro | Valore | Descrizione |
|-----------|--------|-------------|
| `adjust_for_ambient_noise` | 0.5s | Calibra rumore ambientale |
| `timeout` | 5s | Max attesa inizio parlato |
| `phrase_time_limit` | 10s | Max durata frase |

---

**Gestione errori**:

| Eccezione | Causa | Fallback |
|-----------|-------|----------|
| `AttributeError` | PyAudio non installato | `input()` |
| `WaitTimeoutError` | Nessun parlato rilevato in 5s | `input()` |
| `UnknownValueError` | Audio incomprensibile | `input()` |
| `RequestError` | Errore API Google | `input()` |

---

**Esempio sessione**:

```
🎤 Listening... (speak now)
[utente parla: "nineteen sixty eight"]
👤 You said: nineteen sixty eight
```

```
🎤 Listening... (speak now)
[silenzio per 5 secondi]
❌ WaitTimeoutError
👤 Type instead: 1968
```

---

## 📊 Architettura

```
┌─────────────────────────────────────────────────────────┐
│                       main.py                           │
│                                                         │
│  if USE_SPEECH:                                         │
│      from speech import parla, ascolta                  │
└───────────────────────┬─────────────────────────────────┘
                        │
          ┌─────────────┴─────────────┐
          │                           │
          ▼                           ▼
┌─────────────────┐         ┌─────────────────┐
│     parla()     │         │    ascolta()    │
│                 │         │                 │
│   pyttsx3       │         │ SpeechRecognition│
│   (Offline)     │         │ + Google API    │
└─────────────────┘         └─────────────────┘
          │                           │
          ▼                           ▼
    ┌───────────┐             ┌───────────┐
    │  Speaker  │             │ Microphone │
    └───────────┘             └───────────┘
```

---

## 🔧 Troubleshooting

### PyAudio non installato

**Errore**: `AttributeError: Could not find PyAudio`

**Soluzione macOS**:
```bash
brew install portaudio
pip install pyaudio
```

**Soluzione Linux**:
```bash
sudo apt-get install python3-pyaudio
```

**Soluzione Windows**:
```bash
pip install pyaudio
```

---

### Timeout continui

**Causa**: Microfono non configurato o rumore eccessivo

**Soluzioni**:
1. Verificare permessi microfono
2. Parlare più vicino al microfono
3. Ridurre rumore ambientale
4. Aumentare `timeout` se necessario

---

### Voce sbagliata

**Soluzione**: Controllare voci disponibili:
```python
import pyttsx3
tts = pyttsx3.init()
for voice in tts.getProperty('voices'):
    print(voice.id, voice.name)
```

---

## 📝 Integrazione con main.py

```python
# main.py
USE_SPEECH = "--speech" in sys.argv

if USE_SPEECH:
    try:
        from speech import parla, ascolta
    except ImportError:
        USE_SPEECH = False

def lara(msg):
    print(f"\n🏺 Lara: {msg}")
    if USE_SPEECH:
        parla(msg)

def get_input():
    return ascolta() if USE_SPEECH else input("\n👤 You: ").strip()
```

**Attivazione**: `python main.py --speech`

