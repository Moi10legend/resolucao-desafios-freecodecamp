function checkEligibility(athleteWeights, sledWeight) {
  let totalWeight = sledWeight
  for(let i = 0; i < athleteWeights.length; i++){
    totalWeight += athleteWeights[i]
  }

  if (athleteWeights.length === 1 && (totalWeight > 247 || sledWeight < 162)){
    return "Not Eligible"
  }else if(athleteWeights.length === 2 && (totalWeight > 390 || sledWeight < 170)){
    return "Not Eligible"
  }
   else if(athleteWeights.length === 4 && (totalWeight > 630 || sledWeight < 210)){
    return "Not Eligible"
  }else{
     return "Eligible"
   }
}

console.log(checkEligibility([80], 170))