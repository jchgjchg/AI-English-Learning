interface Props {

  content:string

}


export default function AIExplanation({
  content
}:Props){


  return (

    <section className="
      mt-6
      rounded-xl
      bg-blue-50
      p-5
    ">

      <h3 className="
        font-bold
        text-lg
      ">
        🤖 AI老师
      </h3>


      <p className="
        mt-3
        whitespace-pre-line
      ">
        {content}
      </p>


    </section>

  )

}