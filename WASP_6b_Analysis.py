import numpy as np
import matplotlib.pyplot as plt
import astropy as aspy
import lightkurve as lk

# going to try to create a code to analyze an exoplanet transit light curve, in this case WASP-6b specifically

# first step is to get the data from somewhere, so:

# define the TIC code of the target
TIC = 'TIC 204376737'

# search the data
search_data = lk.search_lightcurve(TIC, author = 'SPOC')

# downloads a single file which is attributed to the variable lc
lc = search_data.download()

table_format = lc.to_table() # converts the light curve to a table format, which is easier to work with
talbe_format = table_format.to_pandas().describe()
print(table_format) # prints the table to the console, so we can see what it looks like
print(lc.flux) # prints the flux values to the console, so we can see what they look like
print(lc.sap_flux) # prints the sap flux values to the console, so we can see what they look like
print(lc.pdcsap_flux) # prints the pdcsap flux values to the console, so we can see what they look like))

# plots the light curve in the lk library, but because visual studio cant display it, we use matplotlib to display it using plt.show()
# to clean the data, we need to normalize and reduce the noise that is present in the plot
lc.normalize().remove_nans().plot()
plt.show()


# now, try to do a calculation to figure out out the diameter of WASP-6b, using transit depth and the radius of the star.

star_rad = 0.87 # in solar radii
estfluxdiff = np.max(lc.pdcsap_flux) - np.min(lc.pdcsap_flux)                       # finds the maximum flux from the table and the minimum to calculate the flux difference
WASP_rad = star_rad * np.sqrt(estfluxdiff/np.max(lc.pdcsap_flux))              # the formula to calculate the estimated radius of WASP-6b
print(WASP_rad)

