print("Loan recommended system")
name=str(input("Enter applicants name"))
Fuliza_Limit=int(input("Enter fuliza limit"))
Monthly_Salary=int(input("Enter monthly salary"))
CRB_Status=str(input("Enter CRB status(Listed or not listed)"))
print("Negative values are not accepted for fuliza limit or salary")
if Fuliza_Limit>10000 :
 if Monthly_Salary>50000:
    CRB_Status=="Not listed"
    Loan_Category="Platinum loan"
    Maximum_Loan_Limit=1000000
    Remarks=("Excellent borrower")
elif Fuliza_Limit>=5000 and Fuliza_Limit<=10000:
    Monthly_Salary>=30000 and Monthly_Salary <=50000
    CRB_Status="Not listed"
    Loan_Category="Gold loan"
    Maximum_Loan_Limit=500000
    Remarks="Reliable borrower"
elif Fuliza_Limit<5000:
    Monthly_Salary<30000
    CRB_Status="Not listed"
    Loan_Category="Silver loan"
    Maximum_Loan_Limit=100000
    dRemarks="Fair borrower"
else:
      CRB_Status="Listed"
      Loan_Category="Not eligible"
      Maximum_Loan_Limit=0
      Remarks="CRB issues detected"
print("name: ",name)
print("fuliza limit: ",Fuliza_Limit)
print("monthly salary: ",Monthly_Salary)
print("CRB status: ",CRB_Status)
print("loan  category: ",Loan_Category)
print("Maximu loan limit: ",Maximum_Loan_Limit)
print("Remarks: ",Remarks)
