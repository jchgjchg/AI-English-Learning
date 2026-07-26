export function calculateScore(
  target: string,
  spoken: string
): number {

  const a = target
    .toLowerCase()
    .replace(/[^\w\s]/g, "")
    .trim()

  const b = spoken
    .toLowerCase()
    .replace(/[^\w\s]/g, "")
    .trim()

  if (a === b) {
    return 100
  }

  const targetWords = a.split(/\s+/)

  const spokenWords = b.split(/\s+/)

  let same = 0

  targetWords.forEach(word => {

    if (spokenWords.includes(word)) {
      same++
    }

  })

  return Math.round(
    same / targetWords.length * 100
  )

}