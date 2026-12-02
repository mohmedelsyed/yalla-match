
const API_URL = 'http://127.0.0.1:5000'

export async function predictPlayerSkill(skills) {
  const response = await fetch(`${API_URL}/predict-skill`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json'
    },
    body: JSON.stringify(skills)
  })

  const data = await response.json()

  if (!response.ok) {
    throw new Error(data.error || 'Skill prediction failed')
  }

  return data.skill_score
}
