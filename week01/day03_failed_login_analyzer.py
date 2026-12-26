
# Day 3 - Python Cybersecurity
# Project: Failed Login Analyzer

failed_logins = [2,5,1,7,3,8,2,6]
 
suspicious_count = 0
 
print("====  FAILED LOGIN ANALYZER ====")

for attempts in failed_logins:
 print ("failed attempts:", attempts)


 if attempts >= 5:
      print("Warning: Suspicious login activity! ")
      suspicious_count += 1

print("----------------------------")
print("Total suspicious events:", suspicious_count)