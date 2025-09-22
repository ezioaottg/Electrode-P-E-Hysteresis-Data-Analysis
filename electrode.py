import numpy as np
import pandas as pd


class Electrode_Data:
    def __init__(self,
                 measurement_path: str
                 ):
        self.__df = self.read_csv(self)
        self.__measurement_path = measurement_path

    def read_csv(self) -> pd.DataFrame:
        try:
            df = pd.read_csv(self.__measurement_path, sep = "\t",encoding = 'latin1', engine = 'python')
        except:
            raise Exception("Invalid path for electrode data!")
        return df
    
    def area(self, corrected = True):
        radius1 = np.array(self.__df['x'])/2
        radius2 = np.array(self.__df['y'])/2
        missing_area = np.array(self.__df['miss'])

        area = (np.pi * (radius1) * (radius2))
        corrected_area = area - area*(missing_area/100)
        
        self.__df['area'] = area
        self.__df['corrected area'] = corrected_area

        if corrected:
            return corrected_area
        else:
            return area
    
    def radii_uncertainty(self,
                          missing: float = 0.10,
                          not_missing: float = 0.02):
        
        missing_area = np.array(self.__df['miss'])

        radii_uncertainty = []
        for miss in missing_area:
            if miss:
                radii_uncertainty.append(miss)
            else:
                radii_uncertainty.append(not_missing)
        radii_uncertainty = np.array(radii_uncertainty)

        return radii_uncertainty
    
    def area_uncertainty(self):
        radius1 = np.array(self.__df['x'])/2
        radius2 = np.array(self.__df['y'])/2

        deriv_r1 = np.pi * radius2
        deriv_r2 = np.pi * radius1

        uncertainty = np.sqrt((deriv_r1 * radius1)**2 + (deriv_r2 * radius2)**2)
        self.__df['area uncertainty'] = uncertainty

        return uncertainty
    


    






        
        
