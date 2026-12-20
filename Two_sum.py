def two_sum(nums, target):
    for i in range(len(nums)):
            candidato = i
            for j in range(i + 1, len(nums)):
                objetivo = target - nums[candidato]
                if nums[j] == objetivo:
                    candidato_2 = j
                    return [candidato, candidato_2]
    
                
                
# Otro método

def two_sums(nums, target):
    diccionario = {}
    for i in range(len(nums)):
        restante = target - nums[i]
        if restante in diccionario:
            return [i, diccionario[restante]]
        diccionario[nums[i]] = i
nums = [2,6,4,8,5]
target = 9

resultado = two_sums(nums, target)
print(resultado)
