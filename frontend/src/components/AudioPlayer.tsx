interface Props {

  src:string

}


export default function AudioPlayer({
  src
}:Props){


  return (

    <div className="mt-6">

      <h3 className="
        font-bold
        mb-3
      ">
        🔊 课文朗读
      </h3>


      <audio
        controls
        className="w-full"
        src={src}
      />

    </div>

  )

}