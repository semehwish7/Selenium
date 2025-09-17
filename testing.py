import time
from selenium import webdriver
from selenium.common import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC, wait

#setup driver
driver = webdriver.Chrome()

#maximize window
driver.maximize_window()

#implicit wait
driver.implicitly_wait(10)


## Website
driver.get("https://fms-staging.hypernymbiz.com/")
#
# try:
#     # ----------------------------- Login page
#     driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[1]/input").send_keys("hntestingme78@yopmail.com")
#     print("✅ Email entered")
#
#     driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[2]/div/input").send_keys("AcMi#b*9RR)8")
#     print("✅ Password entered")
#
#     driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button").click()
#     print("✅ Login clicked")
#     time.sleep(5)
#
#     # ----------------------------- Skip authentication page
#     try:
#         skip_auth = WebDriverWait(driver, 5).until(
#             EC.element_to_be_clickable((By.XPATH, "/html/body/ngb-modal-window/div/div/app-mfa-setup/div[2]/div/div[2]/button"))
#         )
#         skip_auth.click()
#         print("✅ Skip Authentication clicked")
#     except TimeoutException:
#         print("ℹ️ No Authentication popup found")
#
#     # ----------------------------- Reset password skip
#     try:
#         reset_skip = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button[2]")
#         reset_skip.click()
#         print("✅ Reset password page appeared, clicked Skip")
#     except NoSuchElementException:
#         print("ℹ️ Reset password page not found, moving to Dashboard")
#
#     # ----------------------------- Dashboard
#     wait = WebDriverWait(driver, 20)
#     dashboard_element = wait.until(
#         EC.visibility_of_element_located((By.XPATH, "//span[normalize-space()='Dashboards']"))
#     )
#     print("✅ Dashboard opened")
#
#     # ----------------------------- Fleet Menu
#     fleet_menu = wait.until(
#         EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[3]/a/span/mat-icon"))
#     )
#     fleet_menu.click()
#     print("✅ Fleet menu opened")
#
# except Exception as e:
#     print("❌ Error occurred:", e)
#
# finally:
#     time.sleep(5)
#     driver.quit()





#website url
driver.get("https://fms-staging.hypernymbiz.com/")

#----------------------------- login page
try:
#input email
 driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[1]/input").send_keys("hntestingme78@yopmail.com")

 print("email enter succesfully")


#input password
 driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/div[2]/div/input").send_keys("AcMi#b*9RR)8")

 print("password enter succesfully")

#login button
 driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button").click()

 print("Login Successfully")
 time.sleep(5)

#----------------------------- skip authentication page

 driver.find_element(By.XPATH, "/html/body/ngb-modal-window/div/div/app-mfa-setup/div[2]/div/div[2]/button").click()

 print("skip authentication Successfully")

#----------------------------- skip for now page (reset password)
 try:

  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-login/div[1]/div[2]/div[2]/div/form/button[2]").click()

  print("✅ Reset password page appeared, clicked Skip.")
 except NoSuchElementException:
    # If not found in 5 seconds, just continue
  print("ℹ️ Reset password page not found, moving to next page.")
#----------------------------- dashboard

#explicit wait
 time.sleep(10)

 dashboard_element = wait.until(
    EC.presence_of_element_located((By.CSS_SELECTOR, ".icon.ion-ios-home")))
 print("Dashboard opened")



#----------------------------- fleet
 time.sleep(10)
 driver.find_element(By.CSS_SELECTOR,"a[id='fleets'] mat-icon[role='img']").click()
 print("fleet menu opened")
# #
 time.sleep(10)
except NoSuchElementException:
 print("Login failed!")

#  manage_fleet = driver.find_element(By.XPATH, "//span[contains(text(),'Manage Fleets')]")
#  manage_fleet.click()
#  print("select manage fleet")
#
#
#  manage_fleet_element = wait.until(
#     EC.presence_of_element_located((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[3]/div/div[4]/span/a/span/span[3]")))
#  print("manage fleet page opened")
#
#
# #-------------------------------vehicle list page
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[2]/div[1]/ul/li[1]/a").click()
#  print("vehicle page")
# #-------------------------------vehicle icon
#  driver.find_element(By.XPATH, "//i[@class='ri-filter-2-fill']").click()
#  print("vehicle icon")
# #-------------------------------new vehicle
#  driver.find_element(By.XPATH, "//button[@class='btn btn-lg btn-primary btn-block btncolor ng-star-inserted']").click()
#  print("new vehicle")
#
# # #---------------- form filling
#
# #_-----------image upload
#
#  upload_input = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[2]/div/div/div/input")
#  upload_input.send_keys(r"C:\Users\DELL\Downloads\fmb125-600-1-1.png")
#  print("image uploaded")
#  time.sleep(10)
# #----------------- vehicle registration no
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[1]/div/div/input").send_keys("vehi98")
#  print("entered vehicle registration no")
#
# #----------------- vehicle Engine no
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[2]/div/div/input").send_keys("ENveh8")
#  print("entered engine no")
#
# #----------------- vehicle Chassis No.
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[3]/div/div/input").send_keys("999")
#  print("entered Chassi no")
#
# #----------------- make
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[4]/div/div/input").send_keys("cultus")
#  print("entered make")
#
# #----------------- model no
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[5]/div/div/input").send_keys("model 031")
#  print("entered model no")
#
# #----------------- year
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[6]/div/div/input").send_keys("2009")
#  print("entered year")
#
# #----------------- vehicle color
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[7]/div/div/input").send_keys("black")
#  print("entered color")
#
# #----------------- odo
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[8]/div/input").send_keys("65")
#  print("entered ODO")
#
# #----------------- engine capacity
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[9]/div/input").send_keys("1031")
#  print("entered engine capacity")
#
# #----------------- wheels
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[10]/div/input").send_keys("4")
#  print("entered wheels")
#
# #----------------- fuel tank
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[11]/div/input").send_keys("5000")
#  print("entered fuel tank")
#
# #------------------------ type of purchase
# # locate dropdown element
#  purchase_dropdown = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[12]/div/select")
#
# # wrap into Select class
#  select_fuel = Select(purchase_dropdown)
#
# # select by visible text
#  select_fuel.select_by_visible_text("Leased")
#  print("type of purchase entered")
#
# #------------------------ fuel type
# # locate dropdown element
#  fuel_dropdown = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[13]/div/select")
#
# # wrap into Select class
#  select_fuel = Select(fuel_dropdown)
#
# # select by visible text
#  select_fuel.select_by_visible_text("Petrol")
#  print("fuel type")
#
#  time.sleep(5)
#
# #------------------------  type of vehicle
# # locate dropdown element
#  vehicle_dropdown = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[14]/div/select")
#
# # wrap into Select class
#  select_fuel = Select(vehicle_dropdown)
#
# # select by visible text
#  select_fuel.select_by_visible_text("default")
#  print("type of vehicle")
# # #------------------------ device attached
#
#
# # Step 1: Click dropdown to open options
#  device_dropdown = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[15]/div/p-dropdown/div/div[2]/span"))
#  )
#  device_dropdown.click()
#
# # Step 2: Select option (for example "Device 1")
#  device_option = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[15]/div/p-dropdown/div/div[4]/div[2]/ul/p-dropdownitem[1]/li/span"))
#  )
#  device_option.click()
#  print("device attached")
# # #------------------------ date
#  time.sleep(10)
#
#
# # Step 1: Click input to open calendar
#  date_field = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[16]/div/p-calendar/span/input"))
#  )
#  date_field.click()
#
# # Step 2: Click today's date (calendar highlights today with a special class)
#  today = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[1]/div[1]/div/div[16]/div/p-calendar/span/div/div/div[2]/table/tbody/tr[5]/td[3]/a"))
#  )
#  today.click()
#
#  print("date selected")
#  time.sleep(2)
#
# # #------------------------ speed checkbox
#
#  checkbox = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[1]/div/div/div[1]/div/div/input")
#  checkbox.click()
#  print("checkbox selected")
#
# # #------------------------ speed feild
#
#  driver.find_element(By.XPATH,"/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[1]/div/div/div[2]/div/input").send_keys("47")
#  print("speed entered")
#
#
# # #------------------------ Harsh Acceleration checkbox
#
#  checkbox = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[2]/div/div[1]/div")
#  checkbox.click()
#  print("Harsh Acceleration checkbox selected")
#
#
# # #------------------------Sharp Turning checkbox
#
#  checkbox = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[2]/div/div/div/form/fieldset/div[2]/fieldset/div[2]/div/div[4]/div")
#  checkbox.click()
#  print("Sharp Turning selected")
#
# # # #------------------------ save button
#  driver.find_element(By.XPATH,"/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[3]/div/div/div[3]/button[2]").click()
#  print("saved")
#
#  time.sleep(10)
#
# #------------------------ vehicle saved successfully
#
#  ok_button = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='OK']"))
#  )
#  ok_button.click()
#  print("vehicle saved successfully")
##-------------------------------------------------------
# #------------------------ select fleet
#  fleet_opt = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[2]/div[1]/ul/li[3]/a")
#  fleet_opt.click()
#  print("select fleet")
#
# #------------------------ fleet icon
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[2]/div[1]/div/a/i").click()
#  print("fleet icon")
# #-------------------------------new fleet
#  driver.find_element(By.XPATH, "/html/body/ngb-popover-window/div[2]/div[2]/div[1]/button").click()
#  print("new fleet")
# #-------------------------------new fleet form
# #name
#  driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[2]/div/div/div/form/fieldset/div/div[1]/div/div/input").send_keys("test098")
#
# #------------- select vehicle
#
# # Step 1: Click dropdown to open options
#  vehicle_dropdown = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[2]/div/div/div/form/fieldset/div/div[2]/div/p-multiselect/div/div[2]/span"))
#  )
#  vehicle_dropdown.click()
#
#  checkbox1_vehicle = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[2]/div/div/div/form/fieldset/div/div[2]/div/p-multiselect/div/div[4]/div[2]/ul/p-multiselectitem[1]/li/div/div")
#  checkbox1_vehicle.click()
#  print("checked  abc123 ")
#
#  checkbox2_vehicle = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[2]/div/div/div/form/fieldset/div/div[2]/div/p-multiselect/div/div[4]/div[2]/ul/p-multiselectitem[4]/li/div/div")
#  checkbox2_vehicle.click()
#  print("checked  code123 ")
#
#
#  wait = WebDriverWait(driver, 20)  # wait up to 20 sec
#  close_btn = wait.until(EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[2]/div/div/div/form/fieldset/div/div[2]/div/p-multiselect/div/div[4]/div[1]/a")))
#  close_btn.click()
#
#  driver.find_element(By.XPATH,
#                     "/html/body/app-root/div[2]/app-dashboard/div/div/app-manage-fleets/div[2]/div[5]/div/div/div[3]/button[2]").click()
#  print("saved fleet")
#
# #------------------ ok button of fleet
#  oky_button = WebDriverWait(driver, 10).until(
#     EC.element_to_be_clickable((By.XPATH, "//button[normalize-space()='OK']"))
#  )
#  oky_button.click()
#  print("fleet saved successfully")
#--------------------------------------------
#--------------------------------------  playback
playback = driver.find_element(By.XPATH,
                               "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[3]/div/div[2]/span/a/span")
playback.click()
print("select playback")

#--------------------- select fleet
time.sleep(3)

dropdown = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-playback/div[2]/div/div[1]/div/div/div/app-filters/form/div[2]/div/p-dropdown/div/div[3]"))
 )
dropdown.click()
print("✅ Dropdown opened")

# Step 2: Click option with text "test098"
option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-playback/div[2]/div/div[1]/div/div/div/app-filters/form/div[2]/div/p-dropdown/div/div[4]/div[2]/ul/p-dropdownitem/li"))
 )
driver.execute_script("arguments[0].click();", option)  # JS click is safer
print("✅ Selected fleet: metest")


print("🎉 Fleet selected successfully")
time.sleep(5)
#--------------------- select vehicle
dropdown = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-playback/div[2]/div/div[1]/div/div/div/app-filters/form/div[5]/div/p-dropdown/div/div[3]"))
 )
dropdown.click()
print("✅ Dropdown opened")

# Step 2: Click option with text "me123"
option = WebDriverWait(driver, 10).until(
    EC.element_to_be_clickable((By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/div/app-playback/div[2]/div/div[1]/div/div/div/app-filters/form/div[5]/div/p-dropdown/div/div[4]/div[2]/ul/p-dropdownitem/li"))
 )
driver.execute_script("arguments[0].click();", option)  # JS click is safer
print("✅ Selected fleet: me123")
time.sleep(5)
#--------------------- time interval

driver.find_element(By.CSS_SELECTOR,"label[for='445']").click()
time.sleep(5)

#---------------------------- date time range

time.sleep(5)

#________-------------------
# # 4️⃣ Change Minutes
#  minute_down = wait.until(EC.element_to_be_clickable((By.XPATH, "//div[contains(@class,'p-datepicker-timeonly')]//button[contains(@class,'p-datepicker-minute-down')]")))
#  minute_down.click()  # decreases minutes
#  time.sleep(1)

# 5️⃣ Confirm (sometimes clicking outside closes popup)
print("✅ End date and time selected successfully")



#----------------------------search button
driver.find_element(By.XPATH,
                    "/html/body/app-root/div[2]/app-dashboard/div/div/app-playback/div[2]/div/div[1]/div/div/div/div/button[1]").click()
print("search")

time.sleep(10)

#---------------------------ok
driver.find_element(By.CSS_SELECTOR,"button[class='swal2-confirm swal2-styled']").click()
print("ok")

#--------------------play
driver.find_element(By.CSS_SELECTOR,".btn.btn-xs.btn-info.ng-star-inserted").click()
print("play")


#-------------------------------------------------------- track device
#  real_time_track = driver.find_element(By.XPATH, "/html/body/app-root/div[2]/app-dashboard/div/app-sidebar/mat-sidenav-container/mat-sidenav/div/mat-nav-list/div[1]/div[3]/div/div[1]/span/a/span/span[3]")
#  real_time_track.click()
#  print("select real time track")
#
# #----------------------------------- real time tracking ------------------------
#  driver.find_element(By.XPATH,"/html/body/app-root/div[2]/app-dashboard/div/div/app-real-time-tracking/div[2]/div/div[1]/div/app-tracking-filters/form/div[1]/div[2]/div/input").send_keys("vehi98")
#  print("entered vehicle num")
#
#  driver.find_element(By.XPATH,"/html/body/app-root/div[2]/app-dashboard/div/div/app-real-time-tracking/div[2]/div/div[1]/div/app-tracking-filters/form/div[1]/div[3]/div/label/input").click()
#  print("entered checkbox")


#----------------------------- driver close
time.sleep(10)
driver.close()