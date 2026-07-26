export class Recorder {

  private recorder?: MediaRecorder

  private chunks: Blob[] = []

  async start() {

    const stream =
      await navigator.mediaDevices.getUserMedia({

        audio: true

      })

    this.chunks = []

    this.recorder =
      new MediaRecorder(stream)

    this.recorder.ondataavailable = (e) => {

      this.chunks.push(e.data)

    }

    this.recorder.start()

  }

  stop(): Promise<Blob> {

    return new Promise(resolve => {

      if (!this.recorder) {

        resolve(new Blob())

        return

      }

      this.recorder.onstop = () => {

        resolve(

          new Blob(this.chunks, {

            type: "audio/webm"

          })

        )

      }

      this.recorder.stop()

    })

  }

}