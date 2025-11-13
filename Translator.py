import speech_recognition as sr
from enum import Enum
from translate import Translator
import pyttsx3
import keyboard

class Language(Enum):
    ENGLISH = "en-UK"
    CHINESE = "zh-CN"
    FRENCH = "fr-FR"
    SPANISH_SPAIN = "es-ES"
    SPANISH_LATAM = "es-US"
    KOREAN = "ko-KR"
    JAPANESE = "ja-JP"
    GERMAN = "de-DE"

class SpeechToText:
    @staticmethod
    def print_mic_device_index():
        for index, name in enumerate(sr.Microphone.list_microphone_names()):
            print("{1}, device_index={0}".format(index, name))

    @staticmethod
    def speech_to_text(device_index, language=Language.ENGLISH):
        r = sr.Recognizer()
        with sr.Microphone(device_index=device_index) as source:
            audio = r.listen(source)
            try:
                text = r.recognize_google(audio, language=language.value)
                return text.lower()
            except sr.UnknownValueError:
                print("Could not understand audio")
            except sr.RequestError as e:
                print("Could not request results; {0}".format(e))

def check_mic_device_index():
    SpeechToText.print_mic_device_index()

def run_speech_to_text_english(device_index):
    return SpeechToText.speech_to_text(device_index)

def run_speech_to_text_german(device_index):
    return SpeechToText.speech_to_text(device_index, language=Language.GERMAN)

def translate_text(text, to_lang, from_lang):
    translator = Translator( to_lang, from_lang)
    translation = translator.translate(text)
    return translation

def listen_and_translate_from_german():
    text = run_speech_to_text_german(1)
    if text:
        translation = translate_text(text, "en", "de")
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[2].id)
        engine.say(translation)
        engine.runAndWait()

def listen_and_translate_from_english():
    text = run_speech_to_text_english(1)
    if text:
        translation = translate_text(text, "de", "en")
        engine = pyttsx3.init()
        voices = engine.getProperty('voices')
        engine.setProperty('voice', voices[1].id)
        engine.say(translation)
        engine.runAndWait()

if __name__ == "__main__":

    print("German to English: Press F7\nEnglish to German: Press F8\nPress ESC to exit\n")
    keyboard.add_hotkey('f7', listen_and_translate_from_german)
    keyboard.add_hotkey('f8', listen_and_translate_from_english)
    keyboard.wait('esc')