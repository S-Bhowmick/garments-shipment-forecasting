from src.orders import cols
def drift(train,test):
    shift=(test[cols].mean()-train[cols].mean())/train[cols].std().replace(0,float("nan"))
    return shift.to_frame("standardized_difference").assign(review=shift.abs()>.5)
