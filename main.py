from pyscript import document

def average(event):

    num1 = float(document.getElementById("num1").value)
    num2 = float(document.getElementById("num2").value)

    average = (num1+num2) / 2
    document.getElementById("average").innerText = "Average: " + str(average)

    if not (0 <= num1 <= 100 and 0 <= num2 <= 100):
        document.getElementById("average").innerText = "ERROR: Please enter a valid number between 1-100"
        document.getElementById("result").innerText = "Input is invalid."
        return
    
    if average >= 75:
        document.getElementById("result").innerText = "You passed! ✅"
        return
    
    if average < 75:
        document.getElementById("result").innerText = "You failed, try again! ❌"
        return
#These "if" conditions are dependent on the input values. providing a different output for invalid or different averages.
#Conditional statements used to calculate the averages.
        