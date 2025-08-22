import math

def main_petroleum_calculator():
  print("Petroleum industry calculator")
print("_____________________________")
print("select a calcultion:")
print("1.Oil Volume Calculation(Cylinderical Tank)")
print("2.Gas Compressibility Factor(Z-Factor)Estimation(Drankhunk-Abu-Kassem Equation)")
print("3.Pressure Gradient Calculation(Oil Well)")
print("4.Flow Rate Calculation(Darcy's Law-Liner Flow)")
print("5.API Gravity CalculatiOn")
print("6.Exit")

while True:choice = input("Enter your choice (1-16):")
if choic =='1': 
      diameter = float(input("Enter tank diameter(ft):"))
      length =float(input("Enter tank length(ft):"))
      oil_height=float (input("Enter oil heiht(ft):"))
      radius=diameter/2
      volume=math.pi*radius**2*oil_heigth
      print(f"Oil volume:{volume:2f}cubic feet")

elif choice =='2':
       temperature=float(input("Enter temperature(R):")) # Rankine
       pressure=float(input("Enter pressure(psia)"))
       critical_temperature=float("Enter critical temperature(R):")
       critical_pressure=float(input("Enter critical pressure(psia):"))
       Tr=temperature/critical_temperature 
       Pr=pressure/critical_pressure 

       B=0.08644*(critical_pressure/critical_temperature)
       Z=1-B*(pressure/temperature) # Approximatrion
       print(f"Estimated Z-factor:{Z:3f}")

elif choice=='3':
    Oil_gravity=float(input("Enter oil gravity(API):"))
    depth=float(input("Enter depth(ft):"))

    oil_density=62.4*(141.5/oil_gravity + 131.5) #lb/cu.ft
    Pressure_gradient=oil_density/144 #psi/ft
    pressure_bottomhole=pressure_gradient*depth
    print("Bottomhole presssure(approximate):{bottomhole_pressure:.2f}psi")

elif choice=='4':\
       
       permeability=float(input("Enter permeability(md):"))
       area=float(input("Enter area(sqft):"))
       pressure_difference=float(input("Enter pressure difference(psi):"))
       viscositgy=float(inputg("Enter viscosity(cp):"))
       length=float(input("Enter length(ft):"))
    
       permeability_converted=permeability*0.001127 # cnvert md to darcy
       flow_rate=(permeability_coverted * area*pressure_difference)/(viscosity*length) #bbl/day
       print(f"flow rate(approximate):{flow_rate:2f}bbl/day")

elif choice=='5':
    specific_gravity=float(input("Enter specific gravity(water=1):"))
    api_gravity=(141.5/specific_gravity)-131.5
    print(f"API Gravity:{api_gravity:2f}")

elif choice=='6':
    print("Exiting calculator.")
    
else:
    print("invalid choice.please enter a number between 1 and 6.")

if __name__ == "__main__":
 main_petroleum_calculator()


