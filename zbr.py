def pickle_ball_experiment():
    #defining our balls as lists
    balls=['Green','Red','Blue']
    #flipping coins randomly 
    result= random.choice(balls)
    #finding the probality 
    pro=balls.count('Red')/Len(balls)
    proint('The probality of pulling the red balls is=',pro)
    #chcking if red ball is pulled
    if result=='red':
        print('Red ball is pulled')
    else:
        print('Red ball is not pulled')