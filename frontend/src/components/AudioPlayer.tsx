interface Props {

  src: string

}


function getAudioUrl(src: string): string {

  // 如果已经是完整地址，直接使用
  if (
    src.startsWith("http://") ||
    src.startsWith("https://")
  ) {
    return src
  }


  // 获取当前访问前端的主机地址
  const hostname = window.location.hostname


  return `http://${hostname}:8000${src}`

}



export default function AudioPlayer({
  src
}: Props) {


  const audioUrl = getAudioUrl(src)


  return (

    <div className="mt-6">


      <h3
        className="
          font-bold
          mb-3
        "
      >
        🔊 课文朗读
      </h3>


      <audio
        controls
        className="w-full"
        src={audioUrl}
      />


    </div>

  )

}