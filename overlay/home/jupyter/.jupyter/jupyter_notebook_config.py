c.ServerApp.allow_password_change = False
c.ServerApp.allow_root = True
c.ServerApp.base_url = '/jlab'
c.ServerApp.disable_check_xsrf = False
# reached only through the /jlab proxy of nginx: port 8888 is not open to the network
c.ServerApp.ip = '127.0.0.1'
c.ServerApp.root_dir = '/home/jupyter'
c.ServerApp.open_browser = False
c.ServerApp.password_required = False
c.ServerApp.port = 8888 # port on which you want to host the lab
c.ServerApp.allow_remote_access = True
c.ServerApp.token = u''

c.NotebookApp.nbserver_extensions = { 'jupyterlab' : True }
c.NotebookApp.tornado_settings = {'static_url_prefix': '/jlab/static/'}
