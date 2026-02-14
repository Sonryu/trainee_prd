from tools import isp, vel_exaust

I_total = 200
m = 0.3

resultado_isp = isp(I_total, m)
resultado_ve = vel_exaust(resultado_isp)

print(f"(Isp): {resultado_isp:.2f} s")
print(f"(Ve): {resultado_ve:.2f} m/s")