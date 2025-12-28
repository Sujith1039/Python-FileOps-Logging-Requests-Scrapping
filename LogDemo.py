import logging
# logging.basicConfig(level=logging.WARNING, filename='text.log', filemode='w', format='%(asctime)s - %(levelname)s : %(message)s')
handler = logging.FileHandler('test1.log')
formatter = logging.Formatter('%(asctime)s - %(levelname)s : %(message)s')
handler.setFormatter(formatter)
logger = logging.getLogger('LogDemo')
logger.addHandler(handler)
logger.warning("INFO2")