def isp(impulso_total, massa_propelente):
    g = 9.8
    return impulso_total / (massa_propelente * g)

def vel_exaust(specific_impulse):
    g = 9.8
    return g * specific_impulse

if __name__ == "__main__":
    I_total = 200
    m = 0.3

    resultado_isp = isp(I_total, m)
    resultado_ve = vel_exaust(resultado_isp)


    print(f"(Isp): {resultado_isp:.2f} s")
    print(f"(Ve): {resultado_ve:.2f} m/s")
