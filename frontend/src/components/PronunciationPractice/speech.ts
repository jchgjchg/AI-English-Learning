export function startSpeechRecognition(
  onResult: (text: string) => void,
  onListening: (value: boolean) => void
) {

  const SpeechRecognition =
    window.SpeechRecognition ||
    window.webkitSpeechRecognition

  if (!SpeechRecognition) {

    alert("当前浏览器不支持语音识别，请使用 Chrome")

    return

  }

  const recognition =
    new SpeechRecognition()

  recognition.lang = "en-US"

  recognition.interimResults = false

  recognition.continuous = false

  recognition.onstart = () => {

    onListening(true)

  }

  recognition.onend = () => {

    onListening(false)

  }

  recognition.onresult = (event: any) => {

    const text =
      event.results[0][0].transcript

    onResult(text)

  }

  recognition.start()

}