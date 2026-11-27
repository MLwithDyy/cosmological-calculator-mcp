from mcp.server.mcpserver import MCPServer
from astropy.cosmology import Planck18, FlatLambdaCDM
import astropy.units as u

mcp = MCPServer("Cosmology-Physics-Engine")

# Definisi model lokal berdasarkan kalibrasi tangga jarak kosmik SH0ES (Riess et al., 2022)
SH0ES = FlatLambdaCDM(
    H0=73.04 * u.km / u.s / u.Mpc,
    Om0=0.315,
    Tcmb0=2.7255 * u.K
)

@mcp.tool()
def hitung_jarak_kosmologi(z: float) -> dict:
    """
    Menghitung jarak kosmologis (Comoving, Luminosity, dan Angular Diameter Distance)
    dalam satuan Megaparsec (Mpc) menggunakan model standar Lambda-CDM (Planck 2018).
    """
    if z < 0:
        return {"error": "Redshift negatif (blueshift) didominasi gerak pekuliar lokal, bukan ekspansi Hubble."}
    
    d_c = Planck18.comoving_distance(z).to(u.Mpc).value
    d_l = Planck18.luminosity_distance(z).to(u.Mpc).value
    d_a = Planck18.angular_diameter_distance(z).to(u.Mpc).value
    
    return {
        "redshift_z": float(z),
        "model": "Planck18 (Flat Lambda-CDM)",
        "comoving_distance_Mpc": float(round(d_c, 4)),
        "luminosity_distance_Mpc": float(round(d_l, 4)),
        "angular_diameter_distance_Mpc": float(round(d_a, 4))
    }

@mcp.tool()
def hitung_waktu_kosmologi(z: float) -> dict:
    """
    Menghitung laju ekspansi H(z) dalam km/s/Mpc, usia alam semesta pada redshift z,
    dan lookback time dalam miliar tahun (Gyr).
    """
    if z < 0:
        return {"error": "Nilai z harus bernilai positif atau nol."}
        
    hz = Planck18.H(z).to(u.km / u.s / u.Mpc).value
    age = Planck18.age(z).to(u.Gyr).value
    lookback = Planck18.lookback_time(z).to(u.Gyr).value
    
    return {
        "redshift_z": float(z),
        "H_z_km_s_Mpc": float(round(hz, 4)),
        "usia_alam_semesta_Gyr": float(round(age, 4)),
        "lookback_time_Gyr": float(round(lookback, 4))
    }

@mcp.tool()
def bandingkan_hubble_tension(z: float) -> dict:
    """
    Membandingkan luminosity distance (Mpc) dan distance modulus (mag) antara
    model alam semesta awal Planck 2018 (H0 = 67.66) dan alam semesta lokal SH0ES (H0 = 73.04)
    pada redshift z untuk mengkuantifikasi Hubble Tension.
    """
    if z <= 0:
        return {"error": "Gunakan redshift z lebih dari 0 untuk perbandingan ekspansi Hubble."}
        
    dl_planck = Planck18.luminosity_distance(z).to(u.Mpc).value
    dl_shoes = SH0ES.luminosity_distance(z).to(u.Mpc).value
    
    mu_planck = Planck18.distmod(z).value
    mu_shoes = SH0ES.distmod(z).value
    
    selisih_mpc = dl_planck - dl_shoes
    selisih_persen = (selisih_mpc / dl_shoes) * 100.0
    
    return {
        "redshift_z": float(z),
        "Planck18_H0_67_66_dL_Mpc": float(round(dl_planck, 4)),
        "SH0ES_H0_73_04_dL_Mpc": float(round(dl_shoes, 4)),
        "selisih_dL_Mpc": float(round(selisih_mpc, 4)),
        "selisih_persen": float(round(selisih_persen, 4)),
        "Planck18_distance_modulus_mag": float(round(mu_planck, 4)),
        "SH0ES_distance_modulus_mag": float(round(mu_shoes, 4))
    }

if __name__ == "__main__":
    mcp.run(transport="stdio")