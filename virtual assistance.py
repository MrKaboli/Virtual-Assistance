import pyttsx3
import speech_recognition as sr
import pywhatkit
import yfinance as yf
import pyjokes
import webbrowser
import datetime
import wikipedia
wikipedia.wikipedia.USER_AGENT = "KaboliAssistant/1.0 (your-email@example.com)"


# voice / language option
id1 = 'com.apple.speech.synthesis.voice.Albert'
id2 = 'com.apple.voice.compact.it-IT.Alice'
id3 = 'com.apple.voice.compact.sv-SE.Alva'
id4 = 'com.apple.voice.compact.fr-CA.Amelie'
id5 = 'com.apple.speech.synthesis.voice.Bubbles'

#hear the  microphone and return the audio as text

def transform_audio_into_text():


    # store recognizer in variable

    r = sr.Recognizer()

    #set microphone
    with sr. Microphone() as source:

        #waiting time

        r.pause_threshold = 0.8

        # report that recording as began
        print("Say something!")

        # save what you hear as audio
        audio = r.listen(source)

        try:
            # search on google
            request = r.recognize_google(audio, language='en-US')

            # test in test

            print('You said:' + request)

            # return request

            return request
        # incase it doesn't understand audio
        except sr.UnknownValueError:
            # show proof that it didn't understand the audio

            print("Sorry, I didn't get that.")

            # return error

            return "I'm still waiting..."
        # Incase the request cannot be resolved

        except sr.RequestError:
            # show proof that it didn't understand the audio

            print("oops, There is no service.")

            # return error

            return "I'm still waiting..."

        # unexpected error

        except:
            # show proof that it didn't understand the audio

            print("oops, something went wrong.")

            # return error

            return "I'm still waiting..."


# function so the assistance can be heard

def speak(message):


    # start engine of pyttsx3

    engine=pyttsx3.init()
    engine.setProperty('voice', id3)

    # deliver message
    engine.say(message)
    engine.runAndWait()


# inform day of the week
def ask_day():

    # create a variable with today information

    day =datetime.date.today()

    print(day)

    # create variable for day of the week
    week_day = day.weekday()
    print(week_day)

    # name of days
    calendar = {0:"Monday",
                1:"Tuesday",
                2:"Wednesday",
                3:"Thursday",
                4:"Friday",
                5:"Saturday",
                6:"Sunday"}

    # say the day of the week
    speak(f'Today is {calendar[week_day]}')


# inform what time is it

def ask_time():
    # variable with time information
    time = datetime.datetime.now()
    time = f' at this moment it is {time.hour} hours and {time.minute} minutes.'
    print(time)

    #say the time
    speak(time)


# create initial greeting

def initial_greeting():

    # say greeting

    speak("Hello, I'm Kaboli, How can I help you?")


# main fucntion od the assistance

def my_assistance():

    # activate the initial greeting
    initial_greeting()

    # cut-off variable

    go_on = True

    #main loop
    while go_on:

        #activate microphone and save request

        my_request= transform_audio_into_text().lower()

        if 'open youtube' in my_request:
            speak("Sure, I'm opening youtube")
            webbrowser.open('https://www.youtube.com')
            continue


        elif 'open browser' in my_request:
            speak("Sure, I'm opening your browser")
            webbrowser.open('https://www.google.com')
            continue

        elif "what's today" in my_request:
            ask_day()

        elif "what's time" in my_request:
            ask_time()
            continue
        elif 'search wikipedia for' in my_request:
            speak("searching wikipedia")
            my_request = my_request.replace('search wikipedia for', '')
            answer = wikipedia.summary(my_request, sentences=1)
            speak('according to wikipedia: ')
            speak(answer)
            continue
        elif 'search internet for' in my_request:
            speak("sure, i'm on it")
            my_request = my_request.replace('search internet for', '')
            pywhatkit.search(my_request)
            speak("this is what i found")
            continue
        elif 'play' in my_request:
            speak("oh, what a great time, I'll play right now")
            pywhatkit.playonyt(my_request)
            continue

        elif 'joke' in my_request:
            speak(pyjokes.get_jokes())

        elif 'stock price' in my_request:
            share = my_request.split()[-2].strip()
            portfolio = {'apple': 'APPL',
                         'google': 'GOOGL',
                         'amazon': 'AMZN'}

            try:
                search_stock = portfolio[share]
                search_stock = yf.Ticker(search_stock)
                price = search_stock.info['regularMarketPrice']
                speak(f'I found it! The price of {share} is {price}')
                continue
            except:
                speak("Sorry, I didn't find it.")
                continue


        elif 'goodbye' in my_request:
            speak("Goodbye, Have a nice day!")
            break


my_assistance()