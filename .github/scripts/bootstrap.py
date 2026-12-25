import base64
import io
import zipfile
from pathlib import Path

B64 = "UEsDBBQACAgIAAF5mV0AAAAAAAAAAAAAAAAKAAAAbmV3cGlwZS5kYu3dfWwb5R0H8Odsx+f3K31zoS1xWqB1aZumpUDpGITWdBFp2oYEqAo4l/jSHHNs12eXRgiQE6g0sbc/Nk3jbQLGi+imvTCNiTHQKNv+Aontj60r04YmbSr8M0ArQ+zt7vx2dz6/pbYfO/l+fo3tu+defnf33ON7fE5666FBMSUEJuPJaT4V2EGWEIuF3BgIELJ0JyHkMlK0Xv6x5V6vk38YQqwnSUXyMrau+WGXMjH3mTLisuwTAAAAAAAAALTO+osY5amNH9TPDtQHizKIBzzgYb4PC/Q8mudmKbM5lQdX4VUNgzU8aObQr6iG2VwVV1kssOkLbHVlVX2z/OUGy2ZQOY3K+amltuKxrL7lxeW56tnF6sNKw8oNCygMFpdsKxa0oCo3aEXKotiWnoMO9aEFK7LVusPKlqr1wJB9K45lsV7RXx7Vh5adUQ1M0tBGzHPbWtqWrDIZZ6s+m1k1q2GjO7Im1rM7q+y6tqsC9a/S8L7a+pWvNBlXXy51ber8NsZV/7xmbUn99c9wUXnBR4Z4iXJv/hMi/wMAAAAAAACAhYVlLH4+GQ7tU/r/ZAkhvjN2dz5sH9g+4Japwfo+a1zQ3mgAWLQcQ0yAdg7tzfE27QwAAAAALgSzgXYGHcDLvUjsXNrC/Yl7m/sZ9yiX5h7ijtDOCgAAAAAAAGAB8LLWbiYR5WeiopSS7Msd1i1MUpiOp4RwYazLZ7P2MJOCEAkfTcbTCZb7iPiKi1hqtW6wSOlxaSIpJlJiPCYxm7iPvBbraquUSgr8tOR+5QvLGGvQIgl8cmIqPCUvNJ6c8UzLM2uW41IelhDi/qMSzhds/7Y90Pho8f4FgA7QtZtQbBucf7N9j97aAQBq41ll2U47B+gstitoZwAA7Sz//X8AAAAAAAAAWLjy9/8BAAAAAAAAYOEq/P2/160vacP2KqLFcT9ioUSTT1rP/iavAAAAAACgTTH9tDPoaPn7/9xbjhgb14f9+mJ0/b4kjilhu6FieKoF7e0HgCxbkuyoc5au7zL4tdS62F1ksgVrSbRiLezTOPr1cTxF/kc7B4p8b9u30M4BAADaHiPQzqDj1HsBn7//z/2DO82dtuxAdEo0ofLUXGneorhyAAAAAACAxez6eibW/bZ/4f7/R9yvuL9a3kG0czSyzixY3l7aGQAAAAAAADTR7nomNvn//7hPufe4D23XIRDtF409V6Ax3L+mnQEAAAAAABh1lxnPEs33/89zn9ieQCAuNFpXr2HBc0/QzgAAAAAAoJMtzT27sk+F/r+7GJQyAwAAAACAxvA+Ts7SzqFJuNssA7RzgIXhn7QTaLl8/9/7n0aGe6Cx4T2FUONl7ylfTy5W+Jy+73DPcY9yX+Vmu6QuiXZdAoCq7PvJKtPxb7rusZ1pdTYAAE3l+o3rt97fWfHnvAGayTfsO0aIBf/JCtQm//v/3tcQnR606xIAACwIjtcLXxbMcXKeK6wf08kGACjweF4gvqjlJtp5QCfzveP7A3c/46WdRzvh5J85yjmg/79wgnJVAgCAhQH9f4BFD/1/uHDo/5dqq/7/k40Mz6nGhuNhhBKe9z3veX6Ri59457zf9B31PeKb9c04ljiWVDvWAAAAWc4RYxffGyat7+A77yIPtHylBd7nbY/RWzsAQBmWcdoZwEJW+P//RgvxHO2cAAAAAAAAADrFKdoJ1Cj/9/8cT+qDdl4AAG2AdXzbcgvtJNoJg++CXhDnG8wm2jl0Chb3vwAAABou3/+3H2mvsH3cvmF9ZHEF7Tq6SLCnmSnaOSwG2M+t4nyWdgYAAAAAYFD4/v8BbqP3mpJY6znnednzouduJdxPyPF11znXOeeQGv3sgP37XafbLB5v4/jafIN2PQGApmM/R4p/IqfrfbKhhnnsr5D3m5dRO2FvI4/TzqEcZ5r5F+0coPWcac0Z67Yy+FMC7cn9Mnmedg41kNMsVifPw+SXFHO5cJ43yWADl6XZM+fJ9vpm924iV9W7Su/d5BLzEm4n82G9S4MOxt1Z07WY7EfNTaTB8v1/+5nGh/UbCATdoH1+zQf7d2uIdg4AHc5Z4xs2AAAAwKKS//4/9y73Lu1cAAAAAAAAAGBeLqs2QeH7/+e5881PBwAAAAAAAABaypV9yt//Z0OIxR40qyMAQIdy/Jx2BgAAAAA1Kvz+/ybEYg/adREA2pXjz5Yf0M4BoEZukbhj8jPbQzsTAACAtpPv/ztuQCz2oF0XAQCgg7Cd/RfKAQAAFqP89/8dN7pW5KOrF9HZ4R6df9Cuka1gXUbs8qNDfZSU+q8pmyLu/EuJsOus/6WQIABQ52D3EfbLJNLs9bCyN5X1pZq9JgAAAACl/89wZ4n8DwAAAAAAAAA6z/pNVrL/qj5+l7B9MiJM9u0aj+yY3HHtjmv4ncKO7Vfz/LY+4er89/991/ue0cQJ2skDAAAAAABAW2FO084ALki+/+/9kj5o5wUAAAAAALCAWe6lnQEsOtnv/6eJ/A8AAAAAAAAAGinjsNpJaG1mIJ48ujUhJgTlZ2simj4qxrYmBCGZSo8LB+XnEfl5KpVKSNf19h4VU1Pp8a0T8enegdikGBNTM4PxeKJvx7Zrew/K8ys/W8bTYjQlxrZklyX1JoWowEuC1BuJ3xuLxvmIPCYR7xVjEeHE1nukeMzruoIsYc4S7nnfV3y7vY95znjuYM66tjpedZ5z9LHXdvFdq2x7rU9Zfsx8i3xA3pCjDhtW2P27VzBEXZ90LCqmhDCfTsXV4fCkIETCfcqjPxNcxvpv38JkjshFzdrti8zcHpb1r17NnLwrxY9HBSmVFPhpKffk3DMc6h8JBUb6bxoMBcZyY8cCG8fSYmQsMDA0EtoXGg4cHB7Y3z98OHBL6HCgf3TkwMCQPN/+0NBIYOiA/DM6OLhZnllIHhcnhLB2Rk1xOhkdC4yE7tDNkxJTUaF0dDaPcGomYVIYSSf5lBiPma8loVRvIVk6W74kXEhEWf9Ueno8xotR3djjonBveCKejqUK61CmFU6k0rw8pbqgcIRPCYU5dOOKs4iSduown0gk4yfEaX36mwPyZAlejJRsT2Bv6Ob+0cGRwLZgJnAR6x/dyWT2qCdN9sxJRPmZqCilwrn9dY98RuVfixGz0mW54z0wtDd0h5xfDYsZCxwYCoyZTaNUk+JkwcyhJaw/vpOZdVdLsTBSjGRHqNOaTbo0l+/o0MCh0VrSNl905W3QzDMmHzTNbMF9nN1/ZGe5lss0gz6zsRfNjfhY/86dzMlb1LPQbBqzcUv052ctW2B2VmgOpkmpdj+VFmvO/Yq7anPg5gPDoYF9Q6VTBgPDoZtDw6GhPaFbixshjWVbmaBycEYP7lW2c0//rXv694aUMXtDgyHNmL3KEobV3TAwNDAy0D84eDg3MrTXsG5NpdStOd+8NWy9wcxxD+u//HJmrlfTuMpHRz7bta99Zs1stkh/EpkdHrnNOJoUJCmcEqeFqkdIs+1N3CvBjMPN+geCTOZKzcmeW8OUfHDjyZliE6If7zVrg8rNmj1z9aWGdmd2k5P1B4PMQ5z2GOSm1Q+5TY+D6WLNjgQ/MaEcB10rry2XL6oEPmV456h+oAxLbupx2+2y+w8EyzVohqPQpx/2uH5KHMolRabLwfpDq5nMNSUHXwoXLwOU99TcWFeFdtx8Ru2BVy9INJcXuauJICHM07Qvr6CSB+2sf4/cSnRrK4rAJyemiqe6Oqgf6TBtIszmy1UTXVG2tqilwcwNXWrjMLsr2zjoJtQPsYbGoWSZE3JdVK7cSi7zqlz55jPNXSvWd2EdzKy1sf5DG5jMAe0+TI9LE0kxoaRTcsppy+yVTrwKC8ntV+0UZU7Cg1a7/8ormcPZ/ZttUSThWFqITRgHu3R72FC4McZPC5vloeCs38L6N2xg5qazy9QmoRuwGY6YMdvm9WHk10q6hQH+OJ/i9V2LXDbjco+jpCsREQqJFpcXT4mT4kS2hk3HIyZvMcHbGbt/yxZmQt0vfCySjMtHa1pI8XKN5I3DVt3eMZYGNkbjE3xUUFcf9Np3yf1/P3GsYT9mH7S/Zu+3MV1/sW5mPmUe4PYzfl/Q+6znU4/6n+jKky4WQrd80d7NZKwmPRoprNSAwtDySj2r7LT6XohaQ9XRwZm1rL+3l8n0qMc1GY9Ph6d5KSXXHPMR3bojW1Ic2KjpS2qq/WYxIsTkHvdMeIqXprIHfnbbGnXduYsn9bOYqLwsud+qtHKRkhGX6s+5knK1ldCciOVOJf08hVNDf4lkWE7JlZGxXH99pGsOGnjNP7ya9R8LMZn7NLVC3Q9Hk/F0Qtes5vrS+jwrTbvWrBrVs/BsJas0h9kRCs7debF8SRdiTu4u1oMy81cqW21SOyqkkS0q97ZZvRbpakthYSbzGmtOYVp9lSnm27y+KZU6e/sldv8XQxU/gS1Xv/oqla5xvpTtEty3Sr7Q69Ff6GlnjCdT4XgyIiSLIy+pVtUL8xjrtFqDi6XBzOf9rL+nh5ndZ6i8xVcXl6uY87tOKL75a8eKE+XbO+3WlLyvJ1ey/v4VTGa1ce+ZtByryu62si2B6Rlf84fyc8uXs/4VK5iT7sLeVX5Wlu7R6j3oes9pXSe56ttBqz72aYtTmhBLjPb1Ue2sr9HOoG1ZnqGdQQ0yo+tZpZs3y+c+v1ZuLOb7jJJhcJ3xU2tdqaEfafqRZ3YOpdTYxpq3vMrtTElUPxcwu8+kb1OK6w4GM8F1xTuO+aY3KUzH5dawePWu7xsbi3sq9LGrLCrbRhsnKtPTzjA98pvsFv2bbMkKlB1kHBkwe88wnbN8QtmuymxPgFW6oHPpbNfEMKFxeIWuJqwzFq9rRidd1zGvfrNPf8dQ6ZyLkpJguTsixZtym/PvOPr+fTCz7VLW393NzPbq7vVIhRecfq8Ud8fGtHnPrey+ULY1l7cu7UpZB3T7IdsN/D9QSwcIed7nmH0OAAAAQAIAUEsDBBQACAgIAAF5mV0AAAAAAAAAAAAAAAAQAAAAbmV3cGlwZS5zZXR0aW5nc61aS4wcRxnutb2O4/XbGz9ir+2s4ySHsJl9xIkNSuJnYnASK7YID6GmprtmprI93Z2u6p1dR0HhkICIEBxIThxQxAGkHEBEAnFDSJGQAIkDB4cDKOISiaDckLjA99ejp3qmZyMkVllnp6u6Hn99//d//1/z7sfBtCyC/S+xNbZQKpEsPMNk71mWT9/1wW9+e+jrf9oabLka7EwyFl9lkcqKa8Hdqldw2cuSeD1/8qkAP1OvDXYEwRb6a6sKHpARS3ioslC+XLKCh6LPuvg3DdNMiY6ImBJZKqtZE5Z2Fy5mWcJZ+odTxWt//uG//7klmPpKML3GkpKv54EKZmWOV7IibCdZtBrylLUT/nLwjWCbCk7KqOA8DduF6PZUyqUMlehzqVg/D1f5BibaM5zoepZ2P/vm37//+++d/itm+bybpQj2DTs9V/bbvHjj3bfmZn7wtzexMSwimHrnJz+PnlLBsTzLyzwseJ9Tr1CK2zzMM6nnojVtnVLBvTDQIMywJJGyRC8oZN2M+thl39stRBxGWVL2Uxli2hh2yzn1UMHUIuYxuwzzhG20GXaNHSkeJkIqPc0MxsgL3gmtbYxp+llsx9hx+drNCxevX7msgl1Rj6UpxzpYW44f902ufn359bfe/tUvV7bSXge7cJT7zNkGO91m/DGw3zhiWIgKDo03JmKNq+DIeMOaiHkmG5tY0i77aDo63hRlZSFxnk3rsB+ax1QFzIamww3TtbNSNb6EJwXt61jDpnES2vzrKjidrfECJ8ixvGxVcBm2RSLoN9SAMmcA6B4u+MulgBuwMhZZ2MmiUjoY4AiPb2AhZZuH2KGEX8BGUsDPwpgpZvuckKrgrC/rDgSPUrzAZCqYXlxZabVUcDAvk4Q8D7AgH/Xgdkxyvhpi/D6PBQvb2D0+8DWeGjShy3wpecjXM9omcB3zCFgqwg5LEo2/4WDzdXfEgng3KzbCfilFRJiGCYO7T3fwc+4cLeyoGRrrJW/QMAjNNHbE4x2RoDVsb1Qmh3dgRtjFLPBgDZUBjmA2F6kdS9F/ubfCk/UVxtkgJQ6jwXPM47Z8xDXIkJw5hnUU8yx/34SN5kXWz7SvYZ+sVFkfZxJV6C3gVKHqcbtHb133kMfiScUMGhWOEjwK6wLwZUHoSlWRJXY9R30EGEMT+wzhNJsKvIHfCpa27RQ2W+YxMUjU47QXbAyH7707abMAaNG02YMOuuNTzTUjNuVqkBWrKtg2wFOcuqW4xt7WKPuFvHjphrbjF+EaQ96fM9OGnTKNzPCVBzomrmNmCzixBwPDO+DfM0yEsmwroRIAM9hFG6PjMo57oPqYwkcK8/CIPbyYI+SIXIHmauf3kPEtVRJ+RdpFxzURcdgT7kPEEWIocvJ67LsGP+7y4sCHP/rxv775rccRla65qEQDI7Ru/RCTWw/JmQ4beAee6yFrn31GoaRbIuKqYLvckIr3yYY6BCMcJ0LZHc7Wn9HSS3Q90gaFcIUZ+n09QyczIIFNrn/p6RdPvcjTLzBx6qYOuirYoxFPbgM+6mQOSvZg+2w9LLIBeLqUwI24bYA7XPVRY9ICrpflCOIsch1wJD5PgEhr2JdJpsLl6qSfxvneDbdnyYBtSAqVhQo78NKwzeFoKZ3GcNZDFR+oHkJ9ykTi+1DMO6xMlOWWTlYA8IC++djPV2BsvesKB1lqX71/Il8ACXzgU2Or9XgnPquCViykttWQeQ2MiH2jkMmNNMIp8ZLX97DfejMEkig2KkPcRUhfXfjZXnLC5sUASIkhXqz4HmwPEOVpTMGBghpplU/hecMI/maWWks8xhklEAWhMU6WmpPSYswubeqdn77//tMUqJyoKdMe3Niz/kH9NslLYnWWAxWxbTqJVYAyXRgO5UBAMPmQ2R5zgJeTVOCsiHqhdRqzLERLuGOFFwTn/XlSAh7SLDmVnYHd+akJO9eLHafCYxTfYoxDBgx7SuWyiptVAKYpyOWIfgq8xSs/tvs7a9Fbj8MIgGTwvMQOyqLDcFpEoqzIyjSuhbzxLZfC7TpsUTdQ7/EIQrswiKL5O4LgXffKA/rlGFJiAwbWuJ/w8PDQf42+sXyigq1JNgCd9EUq+hSjRgIa1jvWlGIRHdCPtNwyk1I4pEAKfgl2xqxYdR+ODlXxqsihwROeRtx38VH1DKuXBtgknGEkOgi0Rpx4joQB1KIiopkKQWvWu4A/3y6OGTAYhDtZDbEM4isHYqqZWPwS2I6kjOR9aLmU+zx9cpzGwLU55g5brhuOaa9BJEKTMbVd+O6KuXKmeiq4aBF0/pFHMMoCsogiE/GCk1og3QKQW4ihOjWdP4JIyx/JC5B/sXFm+cKFy89WbCZkIlZrNuxwwqiWC6TpbZgeaifYjZzAginJagQF4ZuDH6Ds4bKMFB1wklXS63CHK0IrKdbKoz29OhqHMpjIBq/Kg/8zmaK0ODbU8CnyRru0x2XL5x49e+6cIyK95nDACgohbu3HR1HvYq7NvJy6AyooAo5uRUdEq1ervYCwH5oUPUCBRP56kWYKI67pB75goc43OAlTxaMRd95jRTLlMM3SCJ12uOWp4K6CJ5gbfL4NboHQN+NFunWXT1m6kWWX/Fen9I2aa073NtQ9/g5lN9SOdBorb+iwTkizIdLC24BuGDIgIrJuQfnTGqEQzjFMjSiTPmXkQJ8hX7CkOqQZH3NGo1Gg1ml0X3QLsoM31eFh2u+zrQPGQcsrKetzTSkgbwiKS89ceOHmlVvhs8/fvBXevHHl0rUL1ylZgGvFZYIJiDfK3M/oHj+rM7pZe7YDRs7SE+TQ1bbHc6bNE6YHJ+BL8qRjU5pa7kYiBXsiixL8KJAjENkKxaPIgTcVGP5Yjy23WgTVE/U3jHZkaUnQAI/bjR3xSCXHyYkRPM9WkYNS2HVhl3Ry7DGZtVvFSUARXGSYLs8kzM7XI56b3MFjPZlwnuvdIorytKt65u0ti7TnZsFqBUbCI+03I9K1nv4ayqilvyeG4Swnzm3I/rZNZrDh+Y0qWFdzsArWfOyvMISykRlNoWzvMCu5imNXH3z8u3f+8rlP/oGc5GotJ3nyNV3bGI9lrRqpTTsa1anUQJAps1jY/ezWNYm4LJiJpNOLrRYhbqeQV0Uh1QtlWo00BVqyUgZ/fTkrbyHzpAKOjkk696jsT0yHCHr5ys1LL1y7ceva88+dunXhIrSuS1gtCUSJAOGB+qjmkqVUmZoEaSfgG1L+GERQ+MU+X/htkhO4x7WcINZebxzAQ69LTF2hwIgZwrlfVeqC4GyPvU7YGv5wCnpG0Sdlt7GNpiHRDq+hZ20iL6p+QIHqBNJKm0m84cXYBsMc1gVOLJw4wy7D28Pc5ALasNOMO7G4iFyeS5KsHm+3gCOC+wveLRMo29Fo6/BVA+YOaH9Ln6bg52dWpsAr2RoWPBCx6unX3r/0HmH+/knBCOYAUUH93q7MfcT5oSsZj6lGE0qpKoGVDNtdPHkA4ZxkqBeuMJkhF+AN+2OewtmnWQijEAfSgVgtudtUpaxBbOddthah80xrl6lffBfkoUdBPAHyrDiGDYLtS2cXl5YWNxWwi86Kf6R8pwaaptLOAb2uphTcKM+KOfC3ULzvlt5AOyu1050Zmx6BPMIoBR8Ik05SsK5paeNJ/ydFvduH0Hq1rvcoaNPObHZR3aQYHG9dJuevvVvtaeoTKltYqrGJS6iLV84qmyjhkWS9ZXSjrnGFPElELr0qoraMnUj3MOHDncwa3ViMpXMOgbVLjeoq47jFnstNEahDyjVclxZll1oQ2KscXZ22Yx5Lsq6RHYjKA97WPGyr5a6qquum4ynmHrvY6sHxzQrXDl12kZ1SD6aBN5YUaWj6PT4lyTCV8XGSvMdVQI2arAu8ij68chWiXawn+wjWJtbRCbEWgF1Xtpm2SfKMLjy6lPnE5nHIzrk9ESnW4pQWzWB0M7FtbZaDJs/V5yoVH2Yz7z+hxcGcqUCQzjKaiTJ0WZVAnU9sn3wqusxk1zVHWqENeneRuEYbKjgzuZ0kX1WWmE14pwEpB7zSe/XwqBaRFG+a6iQzkxeuXc72OT0xA2xnQHnfDfe2lm3Wv8E6aOkUrKpYNHBexbYfjdFdLbl1lb7hXYfN1yns28aJ9S5YJSHLuEHGL1urY3/yyDSS2NkqjI9fC8yPJfWlIrxhw7EoZY3DkTnOkmxG8zrFFq0Vh274gIcukXP63RRmO5uu7KrLkurKzi50j5eBeJc3kYmvERdU5vOklR9NpKl6c1UQtS3rSgdJeii5HBptKIqcVHOF+wgBV79U1e3vn4gdJ3aG4PGO18aokElXfDQ5tt6UArikTu+r648qrpo0JecIZiQtkjCFI5VOru/TWa2kmo7O5kmIIz1C0tyDJB2LTc7/qsvqivy7hbu/6udUrnVyaVL9w9eZXhyLIpNUHq4XPp05XcFzTz2rp6IGK+LJ8dJmrw2CNioyWV1iVaRcXZ9ONK93JbOF6pqHTBra4yyHOu3n9cL+vaasrfHeHGUNoEz9rHazP572T2vFMdqxuuRuanOX9Cca2rwqYFXBa7j6bxrWXMav042RVjauGqWCJ16Zpw/z57+q/4DanD/fevXh4YdF/8Oy/2Hl1a+9SvXLkUKK8yznCIRryTourI4XmYzvwV3PQd8ahUYFfR4T4Va2RhTtZc7f77UkbSK7TtDcdy/c3ZZ2OvftFz1UVvhSYlKy6R6PQ3AT7b1kB556jL6C8ylsXq/zLJ57HDT1IFUkbUzaLIeyEeekS8286wxtgDotDusMuSAbDqOFFgmzLF5jKUlzozInFSipfGUrCQUoPuFM+qaepG2sGJgcQyurnYFbtukWU3G65UAel3W1yqvKx6KbZnDFHshjQF9r8r9I4Z/qcZ2zGa7SXiu99M0OdkBrKvtNGimUJ2V1OYYYoTKc0cg4oWMu9Ry9Z/ZKY3Uu1GQNdb1jcfHhpdbDi8DGffaSSbOiPrAO2Q0RsU/3K179XvR1/R4Bgf6n6wLm0kH8rymS+6ueJp1ZunoDTEe/lzH4Z5ZaOsVcCZeWH11ZOrtwWyBBvs/LBKkUCOrcMNXQkaRwkvI26U+D8qYoUEOsJ+wOaOvY89PadwK5nhrrGNYvKUEU412GjQ3vO9Z0PHxovAvZBPwy3mDzBzjLHKIKcICIdDuDQzcHkr0WJvpGr9nxpulmoPqS1d3VV6B09U5DjWpRCbayy94a6FPB2NBJmj5i5ur4hwDtQnOGSKUitw+NFbJX5t0TEwZIacyfn7/z+p3v3Pn2nTfmH54viwQP9M0qYNfnG1m6QODb4PMUEOwLt65dh9nkWH8lEnpOb8zrkDE3ynB00VEj8JmmElUlGL1w7dVmmq28x0mj2tcW76EIQ6l/zWN14/p/AVBLBwj+zSzIxg8AAJYpAABQSwMEFAAICAgAAXmZXQAAAAAAAAAAAAAAABAAAABwcmVmZXJlbmNlcy5qc29urVpdj9u4FX3fXxG42LfpxPZ8Om/ZJNsGze4GSdBtsQkIWqJtdiRRS1LjcRZ5bFH0H+bf9Fx+SNSHx4uiQSYZSxR1eXnuuede+rdvZibjhWBWMfNrw7VgsuRb/FuxSlm5kRm3UlVm9mzDCyPOML7GR6XZulDZHRMVXxciuZtpISq21nK7s5UwhllZCmN5WbM7cZg9W9ysbhfL66vlzXJ1jQdqVTc106IU5VpoZuRnwWpl/GCrGzfpTu2ZwpSy4oWbkPGt8kPii7da5ixTRVNWhhW8yrGuWvgxs8UMI7yprC74Yc1hOoyyghXSWNO+qdZiw8IK/QJLlcdZXr5+//y7N69e0mTZjleVgDF8jad/8SamF7GIPOM099nEzULei8kb9zIXavoZXqybcvpWphptxJF7/sP0TavhiSOvW6vGTt7BFX1kXeRc79FPcJK6FxrbImCfupPCsLUsJP2we1400a3kTi1+bSTAx5tcKrZRWdNHwAG2NGvBsEgDOMJNRlqAMOeWdzCxWvDS9IELJFuh8T6CweXlfE6vq5uiIMhjt7Uwuz6SjBB3DO8oRS45WzfW4oO4F5VNoqAxgokHResFanORASaa4W7hsNWfsBcxsEtslT6wsjEyI8gqDdv+sMGf1crb52eH3YR3Bwnm39RNupEF7rP1od0A4B+vhYssAEnur2UVHrb0t37Mqlztq0LxnGarMXGy1HjLMArRHH6xvO/36fXVWpXKxQ+WxxurSuxINovxnGkOz9udCEvrW0eBiGtt0DtgdLcTftmCXRpNGKusVkVrVYoC72WilhRUlcQz+Gnh2eGxqXMih2wnaEVYHna/T0nTawZM9fSaI4LH75qGbSXsXuk7jNnjasJfk8M7z0jz3Yu3zqF/RYz0uNm/mm2aKvPvaMPRGfPLbAenIiYotLlkpllbaTEBYYnWQvsU7G4/VggMv3XdpuUCWUDWFhw33DcfU7YhwMpqi6H3MhPwIoKGeINhNgrw2bPV6rJDec0duSOSEYR9oISrRPnbBpkLxpmDsaIkg3wuQ14rpI2m96+RQY0buwYnCIu3lKV7y0bFLZ+9+duffn7ys6j+wuWT9y7BtSimYADFbFSLjLBNJX9gWu3Bv40BDORnD8QJkGvElKqRNHnWDZn1on4IZ1Moyy78yBXtTrHnB0MZTVu2QdyxtUDcVOTi3hvbMLe7plxXXBY9VOdiw5vCBtbYKA34traU9WW77HaLaatO0QD2WOxTopvPbzf5NU2WS+O81VGpRwjRaca4OVQZtko0YrSSEKHioZb60EmL5XJxe7E6bg0AVRCNBpuxRMBPVDkRPqUrEhcnmdtHebqg5XwpclpQgZTPvItU5TfLT+l0z+Xlzfx6sSD7WhnSVDvE5Vjv7FSRE3HzGtjI23uwBHQY8ywzewmV00NOLoBj4bZKcJ3tWAgibxpyISJu9mzubGiAEuPtrcxmf3LlztQpeqOMlWMq8iHbWVubNhkmk9J7KPrAMVbLzIo2qtv1BSj38ytyGjm9brCARm849ozIkWvVVPkwe4/W3Mi4bDb3C88KjPLAIgM2koA+Ck/3cA6hcICLXQxg1RMXe5HsFUygFxqv9jSglJUsKQGN0tX4VgVDNmAj01JNRdmOciUhaZZzfRc+pEAyd7KGfi5ElYn+QobKF+5vaKYYBHgG13A7E8R9pAGgCy3FyYwl6RBQHNBJ4AtMCOXt2YBUVt0zjOf/AAeSVDGihGyrxIDDx9wGFq5hAZv7gfMIngqqKG5F5KxIaTW3O7w+AOrZ06eY5ByFgFYyP49qClysgcDzHBLT8fxTpFPxtNZIC/rw7cXz5y9/6FhOmkLeDZy5EYRaJwxIxYd0nFIsPEixEfBVqCF1wdUQ0NDziGNOyg3IUani2ghLECaR2gZ6b4ZhrlJwVpvhlldXxwPYqWFPF6eI28V6QnIXq6vr1ap1jjOa7bmmLGOmkpoPhZiYAztFReeCAjlyuBSXM1uxunhkKUSLlBaciWF2p6LpTyKYxEGQFrUiG4d4kMdUugQNFA2BBtKiwLtA61TtUSmUZr1P0Q+BcEyzpfj1YizUg56rJwaE0glVL8yaGvApyY0Bwh5TaZrAoraaCqJ7QhkiIC11vLIkPVBy1AGBSDtaGVCd016Upl29W8qtpqX3XtfV6CnFml5JQjxS8VI4CnGVyOzFn5+/e//qA/vhp/cf2Pu3r168fv7GGYcYypsCLyGSaOrU+tvrUKiFLdxzCoidpOg9pLw1KIH69c8R3BhRbEJx0iu+SJe4FA5XEq4obyPpBGRdzU6JinS2m4v53IOw/4jXjLxqCBfg6y7tdYRRY9PkGKptmqBq9EFGu0aXyZvbLjG6lFp4MquVgbvFQyZqXwD0M2chRO1Wjbwpqq3dxe7JVT/FpWI1iIpCUDKfkK29StYTwrCS7RJYTdQ6SpAnJEm3nSMZG7sJQcb6j+Uln43f6tnmfD6ZjUIWuooh7yqfvSQHqVwOOgd5o3nMhPO5h5Q030tt7LsGVxduYFBhs7+r5gPKwq4OdMVE61GiJuo8vXr/4t3rtx9e//Tjkw/Pv0vryRDYWSGdippRZ0RV1EI6qcindFyO2NZpt61TcY9ni3i5J/PzEMYO3Qkwu0qyy4kkSQjEaQtoC+pKgeLlqieFThJb+mjT5bgwRljQxTWxEvUroCl9fRgFyukUOeki12nEAogbgin9tRxve/WGxR3MddZdJIk1yJhc+w7ZtikgWof5MsLND77taNF36QYFp2u2Gn4Pk/cyJ710cT13qD+WbeAOkBHU7OfE4zHAYvN2Qv35Gga6FaZ0A5JsgYxMmjLJSHihpw+AD2vjPZHiiAYTEdX5XWlFYZuy49jQRHBVJAJusbiaL+IUSBSAYBC6kihreb1A1ThdY0cduggEMULNsSY52TVdYzv92NIIfpdWlGa6beVsuAzvHr8cSTrDBFrsJVWIoyKfFHHswPyfdHGKoAcYdTuPSwo1gt1RR5VqV4/ei9BxTZ7D5UvX+49kE2oP5tpN5hTTyGpYfc+j4nOgFUUha9M2+7paxb/MjYk5IQKGzg0marNwu3e2kJwoBODFYhOpmFG9EMcENUE5JpyKuF5yUspvvb5A2t2LtePk0OBOwsSVfuOqMZgcLxx3l2szDzXTpnHTOehNlDcOnumYU3vie9lTbBm7ll4zDiVcJJKkL4UkmBvPZEQ/rs51Am+bNGZiKewah10t/Hhu6hwvK5jTzUbv8SqZWHf4Ll++uo02VoTCZH6+vIqU0pCq8vKIam/TNTGvT/SQOrdCOazB7jE1D6jjkfsk7WK3gQwSmym0JP3yBDFOL1LGGfdAfkcItoOOlnFrBbyXSSXXBjzoBzc2midtiDHzLbqk9kiNOuoEmFh5kwI4WeXCMQU5pxs4OsIMO361urhd3iyp/o4JfdzNH5XmjSW4Ycm5jIdayyCMcf2BsovTjePWk8eVrAX9TANsMZ/SG+3BxvCYLaky+k10n1wzIal91+qr8QmQ62oLqx2zzyJdkKqrodY6YTTuz2fIuv65rj1/FDhR7CTIaU0ImYpxM+os0uossGVc3d4eYHTs5auRWiCrkcAoWIVYahIF72pXQ90ZV7sTxaASQnW8S8Vxm69iFJohv/oC2muQsqZ+bP47YqqVnUlyy7K2kux1NqNfQ0ezX8BTuuc6P12yTjF2ppVpz59aZk7EzVE/p4cwvnHpS8+d4DWEalmPuvi+fe3wfyz5OoT5jtjw0H18tTubnrjXnq1P3EtbeUcHTN8JZ+iu4+D0TddOmv32kaoT8xHW+l8hOfFh/uUs/bjof7zof7z88unLVMMk8WIICYK34ZskqwwbSz4MYdiqDV7XuRc5EW/r6FLYnUoIIPC1z/KueOu+FtELwfjlETed0sMOw+Ol4xQYj0vyZcelp6i93+dZrG4ddVGTMWSo00VVLNaSkwvnghFXtn2FWpInk74Cz+95RXrdi8/YcWwbiSB4jbKfm6FjH63iH0mfwUMkQtZ0TGkFHV2gllNbp/A6JSq3lULo7cAZe/oOUPrVh8EeurLNc5SLU5MeVXSKAGIqfAvGSNsTtK7fQkTQeioUCul54PCc+JEjHsfWc5Lki7Pl/Gxx43nHnSI5VnT7tCEHIj2WdHbSm02WrhuPtED/uUbB/3iSEH/rV03fLr9/C5Kjn5eY/I/LuSs4L9ny4upyeX3+WdZtLHocUP8PxHnwbc9RhfhoWTRJ6NjWHlp7Es/5KGymE8COWkdXWf/gEVQ4HvLozciZLQuPh5APJm/EsiF8qwWbjwz0WSFyj2YNDw53Shc7+90XobqvKZ1FNFEDqrBd19853X30rJDzrjMPBGvHBrIylmLaAc3TfbwUOZ8UBX79OPv6z6//+frvr//6ODv7OGt04S66k1IArBQHVZ0TzA4Y7fi/ffDD6zfwmZl8zsqC7tGTeMzniSGZ0eFFwtfBQcdFY78c7Nozx1wdVdHwq4CUWKgP0AvXcPubL/8FUEsHCIextOcpDQAAeigAAFBLAQIUABQACAgIAAF5mV153ueYfQ4AAABAAgAKAAAAAAAAAAAAAAAAAAAAAABuZXdwaXBlLmRiUEsBAhQAFAAICAgAAXmZXf7NLMjGDwAAlikAABAAAAAAAAAAAAAAAAAAtQ4AAG5ld3BpcGUuc2V0dGluZ3NQSwECFAAUAAgICAABeZldh7G05ykNAAB6KAAAEAAAAAAAAAAAAAAAAAC5HgAAcHJlZmVyZW5jZXMuanNvblBLBQYAAAAAAwADALQAAAAgLAAAAAA="

root = Path('PipePipeClient/app/src/main')
assets = root / 'assets' / 'freevids_bootstrap'
assets.mkdir(parents=True, exist_ok=True)
data = base64.b64decode(B64)
with zipfile.ZipFile(io.BytesIO(data)) as z:
    z.extract('newpipe.db', assets)
    z.extract('newpipe.settings', assets)
print('assets:', sorted(p.name for p in assets.iterdir()))

java = r'''package org.schabi.newpipe;

import android.content.Context;
import android.content.SharedPreferences;
import android.util.Log;

import androidx.preference.PreferenceManager;

import java.io.File;
import java.io.FileOutputStream;
import java.io.IOException;
import java.io.InputStream;
import java.io.ObjectInputStream;
import java.io.OutputStream;
import java.util.HashSet;
import java.util.Map;
import java.util.Set;

/**
 * Copies the FreeVids starter database and settings into place on first launch,
 * so the app opens ready-configured with the bundled PeerTube instance.
 */
public final class FreeVidsBootstrap {
    private static final String TAG = "FreeVidsBootstrap";
    private static final String STATE_PREFS = "freevids_bootstrap";
    private static final String DONE_KEY = "import_done_v1";
    private static final String ASSET_DIR = "freevids_bootstrap";
    private static final String DEFAULT_PEERTUBE =
            "{\"instances\":[{\"name\":\"ميون\",\"url\":\"https://meyon.com.ye\"},"
            + "{\"name\":\"TILvids\",\"url\":\"https://tilvids.com\"}]}";

    private FreeVidsBootstrap() {
    }

    public static void apply(final Context context) {
        final SharedPreferences state = context.getSharedPreferences(STATE_PREFS,
                Context.MODE_PRIVATE);
        if (state.getBoolean(DONE_KEY, false)) {
            return;
        }
        try {
            // 1) starter database
            final File dbFile = context.getDatabasePath("newpipe.db");
            final boolean freshInstall = !dbFile.exists() || dbFile.length() == 0;
            final File dbDir = dbFile.getParentFile();
            if (dbDir != null) {
                //noinspection ResultOfMethodCallIgnored
                dbDir.mkdirs();
            }
            if (freshInstall) {
                copyAsset(context, ASSET_DIR + "/newpipe.db", dbFile);

                // 2) starter settings, only for a fresh install
                final SharedPreferences prefs =
                        PreferenceManager.getDefaultSharedPreferences(context);
                try (InputStream in = context.getAssets().open(ASSET_DIR + "/newpipe.settings")) {
                    final Object obj = new ObjectInputStream(in).readObject();
                    if (obj instanceof Map) {
                        final SharedPreferences.Editor ed = prefs.edit();
                        for (final Map.Entry<?, ?> entry : ((Map<?, ?>) obj).entrySet()) {
                            if (!(entry.getKey() instanceof String)) {
                                continue;
                            }
                            final String key = (String) entry.getKey();
                            final Object value = entry.getValue();
                            if (value instanceof Boolean) {
                                ed.putBoolean(key, (Boolean) value);
                            } else if (value instanceof String) {
                                ed.putString(key, (String) value);
                            } else if (value instanceof Long) {
                                ed.putLong(key, (Long) value);
                            } else if (value instanceof Integer) {
                                ed.putInt(key, (Integer) value);
                            } else if (value instanceof Float) {
                                ed.putFloat(key, (Float) value);
                            } else if (value instanceof Set) {
                                final Set<String> set = new HashSet<>();
                                for (final Object o : (Set<?>) value) {
                                    if (o != null) {
                                        set.add(o.toString());
                                    }
                                }
                                ed.putStringSet(key, set);
                            }
                        }
                        ed.commit();
                    }
                }
            }
            Log.i(TAG, "FreeVids starter data applied, fresh=" + freshInstall);
        } catch (final Exception e) {
            Log.e(TAG, "Failed to apply FreeVids starter data", e);
        } finally {
            state.edit().putBoolean(DONE_KEY, true).apply();
        }
    }

    private static void copyAsset(final Context context, final String name,
                                  final File target) throws IOException {
        try (InputStream in = context.getAssets().open(name);
             OutputStream out = new FileOutputStream(target)) {
            final byte[] buffer = new byte[16384];
            int read;
            while ((read = in.read(buffer)) > 0) {
                out.write(buffer, 0, read);
            }
        }
    }
}
'''

jp = root / 'java' / 'org' / 'schabi' / 'newpipe' / 'FreeVidsBootstrap.java'
jp.write_text(java, encoding='utf-8')
print('wrote', jp)

ap = root / 'java' / 'org' / 'schabi' / 'newpipe' / 'App.java'
s = ap.read_text(encoding='utf-8')
marker = '        NewPipeSettings.initSettings(this);'
if 'FreeVidsBootstrap.apply(this);' not in s:
    if marker not in s:
        raise SystemExit('initSettings call not found in App.java')
    s = s.replace(marker, '        FreeVidsBootstrap.apply(this);\n' + marker, 1)
    ap.write_text(s, encoding='utf-8')
    print('patched App.java')
else:
    print('App.java already patched')
