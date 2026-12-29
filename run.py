"""Astronomy foundations: planetary periods, parallax, light and stellar properties."""
from pathlib import Path
import json
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.constants import h,c,k

OUT=Path("results")
# NASA NSSDC Planetary Fact Sheet (Metric), rounded "distance from Sun" and period values.
SOURCE="https://nssdc.gsfc.nasa.gov/planetary/factsheet/"
PLANETS=["Mercury","Venus","Earth","Mars","Jupiter","Saturn","Uranus","Neptune"]
A_MILLION_KM=np.array([57.9,108.2,149.6,228.0,778.5,1432.0,2867.0,4515.0])
PERIOD_DAYS=np.array([88.0,224.7,365.2,687.0,4331,10747,30589,59800])
AU_KM=149597870.7
WIEN_B=2.897771955e-3

def planck(wavelength_m,temperature_K):
    return 2*h*c**2 / (wavelength_m**5*np.expm1(h*c/(wavelength_m*k*temperature_K)))

def main(output=OUT):
    output=Path(output);output.mkdir(parents=True,exist_ok=True)
    a=A_MILLION_KM*1e6/AU_KM;years=PERIOD_DAYS/365.25
    expected=a**1.5
    planets=pd.DataFrame({"planet":PLANETS,"approx_semimajor_axis_AU":a,"observed_period_years":years,"kepler_predicted_years":expected,"absolute_relative_error_percent":100*np.abs(expected-years)/years})
    planets.to_csv(output/"planetary_kepler.csv",index=False)
    slope,intercept=np.polyfit(np.log10(a),np.log10(years),1)
    fig,ax=plt.subplots(figsize=(7,5))
    ax.loglog(a,years,"o",label="NASA fact sheet (rounded)")
    grid=np.geomspace(.35,35,200);ax.loglog(grid,grid**1.5,"--",label="Kepler: P = a^1.5")
    for n,x,y in zip(PLANETS,a,years):ax.annotate(n,(x,y),xytext=(5,4),textcoords="offset points",fontsize=8)
    ax.set(xlabel="Approximate semi-major axis (AU)",ylabel="Orbital period (Earth years)",title="Kepler's third law in the Solar System");ax.set_xlim(.31,43);ax.legend();fig.tight_layout();fig.savefig(output/"kepler.png",dpi=160);plt.close(fig)
    # Illustrative values: these are NOT real observed stars.
    parallax_mas=np.array([100.,20.,10.,5.,2.,1.])
    apparent_magnitude=np.array([2.,5.,7.,8.,11.,15.])
    distance_pc=1000./parallax_mas
    abs_mag=apparent_magnitude-5*np.log10(distance_pc/10)
    stars=pd.DataFrame({"example":range(1,7),"parallax_mas":parallax_mas,"distance_pc":distance_pc,"apparent_mag":apparent_magnitude,"absolute_mag":abs_mag})
    stars.to_csv(output/"illustrative_parallax_magnitude.csv",index=False)
    # Temperature and luminosity with explicitly invented radii: demonstrates scaling only.
    temp=np.array([3000,4500,5772,8500,12000],float)
    radius=np.array([.4,.7,1.,2.,3.])
    lum=radius**2*(temp/5772.)**4
    pd.DataFrame({"illustrative_T_K":temp,"illustrative_radius_Rsun":radius,"luminosity_Lsun":lum,"wien_peak_nm":WIEN_B/temp*1e9}).to_csv(output/"illustrative_stellar_properties.csv",index=False)
    wave_nm=np.geomspace(100,3000,1500)
    fig,ax=plt.subplots(figsize=(8,4))
    for t in temp[[0,2,4]]:
        spectrum=planck(wave_nm*1e-9,t);ax.plot(wave_nm,spectrum/spectrum.max(),label=f"{t:.0f} K")
    ax.set(xlabel="Wavelength (nm)",ylabel="Normalized spectral radiance",title="Ideal blackbody spectra (illustrative)");ax.legend();fig.tight_layout();fig.savefig(output/"blackbody.png",dpi=160);plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10,4))
    axes[0].plot(parallax_mas,distance_pc,"o-");axes[0].set(xlabel="Parallax (milliarcsec)",ylabel="Distance (pc)",title="Illustrative high-SNR distances");axes[0].set_xscale("log");axes[0].set_yscale("log")
    axes[1].scatter(temp,lum,c=temp,cmap="coolwarm_r");axes[1].invert_xaxis();axes[1].set_yscale("log");axes[1].set(xlabel="Temperature (K)",ylabel="Luminosity / solar luminosity",title="Illustrative temperature-luminosity diagram")
    fig.tight_layout();fig.savefig(output/"stars.png",dpi=160);plt.close(fig)
    # Wavelength redshift example, not a cosmological distance measurement.
    rest_nm=656.28;observed_nm=np.array([656.28,689.094,721.908])
    redshift=observed_nm/rest_nm-1
    pd.DataFrame({"rest_wavelength_nm":rest_nm,"observed_wavelength_nm":observed_nm,"redshift_z":redshift}).to_csv(output/"illustrative_redshift.csv",index=False)
    assert abs(slope-1.5)<.02 and planets.absolute_relative_error_percent.max()<2
    assert stars.distance_pc.iloc[0]==10 and abs_mag[0]==apparent_magnitude[0]
    assert np.allclose(redshift,[0,.05,.1])
    assert np.isclose(lum[2],1)
    info={"planet_source":SOURCE,"kepler_loglog_slope":float(slope),"max_planet_relative_error_percent":float(planets.absolute_relative_error_percent.max()),"tests":"PASS: Kepler scaling, parallax/magnitude, solar normalization, redshift","note":"All stellar and redshift examples are synthetic/illustrative. Only planetary table is from NASA; not a real stellar catalogue."}
    (output/"run_summary.json").write_text(json.dumps(info,indent=2))
    print(planets.to_string(index=False));print(info)
if __name__=="__main__":main()
