# How to install in hostingle

 # Step 01 =  Install python tools
 apt update && apt upgrade -y
apt install -y python3-venv python3-pip python3-dev build-essential git
python3 --version        # should show Python 3.12.x


# Step 02 = Install Django
pip install --upgrade pip
pip install django
django-admin --version       # shows the installed version

# Step 03 = Make a project folder and a virtual environment
mkdir -p /var/www/myproject
cd /var/www/myproject
python3 -m venv venv
source venv/bin/activate     # your prompt will now start with (venv)

# Step 05 = Get your project onto the server and bring your existing project from GitHub (recommended)
git clone https://github.com/GautamChy/gautamChaudhary.np.com .
pip install -r requirements.txt
python manage.py migrate