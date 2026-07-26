interface Props {

  content:string

}


export default function GrammarCard({
  content
}:Props){


  return (

    <section className="
      mt-6
      rounded-xl
      bg-green-50
      p-5
    ">


      <h3 className="
        font-bold
        text-lg
      ">
        📚 Grammar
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