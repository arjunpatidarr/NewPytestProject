import configparser


rawconfigParserObj = configparser.RawConfigParser()
rawconfigParserObj.read("Configuration/config.ini")

class  ReadConfig:

    @staticmethod
    def getAppCredentials(group, key):
        data =  rawconfigParserObj.get(group, key)
        return  data
