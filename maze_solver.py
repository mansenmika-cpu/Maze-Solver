from controller import Robot

TIME_STEP = 64

robot = Robot()

ds = []
dsNames = ['DISTANCE_SENSOR1', 'DISTANCE_SENSOR2', 'DISTANCE_SENSOR3', 'DISTANCE_SENSOR4', 'DISTANCE_SENSOR5', 'DISTANCE_SENSOR6']

for i in range(6):
    ds.append(robot.getDevice(dsNames[i]))
    ds[i].enable(TIME_STEP)

wheels = []
wheelsNames = ['WHEEL1','WHEEL2']
for i in range(2):
    wheels.append(robot.getDevice(wheelsNames[i]))
    wheels[i].setPosition(float('inf'))
    wheels[i].setVelocity(0.0)

limit_time = 50    
counting_time = 0
c = 0 

while robot.step(TIME_STEP) != -1:
    dsValues = []
    for i in range(6):
        dsValues.append(ds[i].getValue())

    right_obstacle = dsValues[3] < 950 or dsValues[4] < 950 or dsValues[5] < 950
    left_obstacle = dsValues[0] < 950 or dsValues[1] < 950 or dsValues[2] < 950
    
    MAX_SPEED = 6.28
    
    leftSpeed = 0.5 * MAX_SPEED
    rightSpeed = 0.5 * MAX_SPEED
    
    if left_obstacle:
        leftSpeed = 0.5 * MAX_SPEED
        rightSpeed = -0.5 * MAX_SPEED
        counting_time += 1
        if counting_time < limit_time:
            while robot.step(TIME_STEP) != -1:
                wheels[0].setVelocity(-0.5)
                wheels[1].setVelocity(0.5)
                c += 1
                if c > 17:
                    c = 0
                    break
                
            
    elif right_obstacle:
        leftSpeed = -0.5 * MAX_SPEED
        rightSpeed = 0.5 * MAX_SPEED
        counting_time += 1
        if counting_time < limit_time:
            while robot.step(TIME_STEP) != -1:
                wheels[0].setVelocity(0.5)
                wheels[1].setVelocity(-0.5)
                c += 1
                if c > 17:
                    c = 0
                    break
    
    else:
        counting_time = 0    
        
    
    wheels[0].setVelocity(rightSpeed)
    wheels[1].setVelocity(leftSpeed)        
               

