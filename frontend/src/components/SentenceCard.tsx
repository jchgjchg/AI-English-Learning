interface Props {

  number:number

  english:string

  chinese:string

  audio:string

  word_analysis?:string

  grammar_analysis?:string

  ai_explanation?:string

  example_sentences?:string

}


export default function SentenceCard({

  number,

  english,

  chinese,

  audio,

  word_analysis,

  grammar_analysis,

  ai_explanation,

  example_sentences


}:Props){


return (

<div
className="
border
rounded-xl
p-5
mb-5
bg-white
shadow-sm
"
>


<div
className="
text-sm
text-gray-400
mb-2
"
>

Sentence {String(number).padStart(2,"0")}

</div>



<div
className="
text-xl
font-bold
"
>

{english}

</div>



<div
className="
mt-2
text-gray-600
"
>

{chinese}

</div>



<audio

controls

className="
mt-4
w-full
"

src={
`http://localhost:8000${audio}`
}

/>



<div
className="
mt-6
space-y-4
"
>


{
word_analysis &&

<div>

<h4 className="font-bold">

📖 单词

</h4>


<p className="
whitespace-pre-line
text-gray-700
">

{word_analysis}

</p>

</div>

}




{
grammar_analysis &&

<div>

<h4 className="font-bold">

📐 语法

</h4>


<p className="
whitespace-pre-line
text-gray-700
">

{grammar_analysis}

</p>

</div>

}




{
ai_explanation &&

<div>

<h4 className="font-bold">

🤖 AI老师

</h4>


<p className="
whitespace-pre-line
text-gray-700
">

{ai_explanation}

</p>

</div>

}




{
example_sentences &&

<div>

<h4 className="font-bold">

🗣 例句

</h4>


<p className="
whitespace-pre-line
text-gray-700
">

{example_sentences}

</p>

</div>

}



</div>



</div>


)


}