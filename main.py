from pyscript import document

def on_submit(event): # Stops the refresh
	event.preventDefault()
			
	username = document.getElementById("username").value
	password = document.getElementById("password").value
	result_box = document.getElementById("result-box")

	# This makes the box visible
	result_box.style.display = "block"

	if len(password) < 8: # Check for minimum length
		remaining = 8 - len(password)
		result_box.innerHTML = f"{remaining} more characters needed."
		result_box.style.color = "#556b2f" # Olive green for warnings
			
	elif password.isalpha() or password.isdigit(): # Check for mix of letters and numbers
		result_box.innerHTML = "Mix letters and numbers!"
			
	else: # Success
		result_box.innerHTML = f"Welcome, {username}!"
		result_box.style.color = "#1a5928" # Dark green for success