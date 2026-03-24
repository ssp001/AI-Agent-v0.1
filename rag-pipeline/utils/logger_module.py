import logging
import sys


logger = logging.getLogger()


# configuring system workflows
system_handeler = logging.StreamHandler(sys.stdout)
file_handeler = logging.FileHandler('app.log')

# formateer congiguration
formatter = logging.Formatter(
    '%(asctime)s - %(lvelname)s - %(name)s - %(message)s')
# setting up how look like the formater should be
system_handeler.setFormatter(formatter)
file_handeler.setFormatter(formatter)

logger.addHandler(system_handeler)
logger.addHandler(file_handeler)

# setting the level up
logger.setLevel(logging.DEBUG)
