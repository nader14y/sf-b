import logging
logger = logging.getLogger(__name__)

def do_something():
    logger.warning('function is called')

def main():
    logging.basicConfig(filename='myapp.log', level=logging.INFO)
    logger.info('My app is started')
    do_something()
    logger.error('Bye!')

if __name__ == '__main__':
    main()