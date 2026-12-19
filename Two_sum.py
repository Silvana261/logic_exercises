def two_sum(nums, target):
    for i in range(len(nums)):
            candidato = i
            for j in range(i + 1, len(nums)):
                objetivo = target - nums[candidato]
                if nums[j] == objetivo:
                    candidato_2 = j
                    return [candidato, candidato_2]
    

nums = [2,6,4,8,5]
target = 9

resultado = two_sum(nums, target)
print(resultado)
                
                
                
# Otro método

def two_sums(nums, target):
    
    vistos = {}
    
    for i in range(len(nums)):
        resto = target - nums[i]
        if resto in vistos:
            return [vistos[resto], i]
        vistos[nums[i]] = i
        
resultado = two_sums(nums, target)
print(resultado)