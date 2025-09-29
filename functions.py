def shopee_rounder(x):
    x = float(x)
    x_parts = str(x).split(".")
    if len(x_parts) > 1:
        dec_part = x_parts[1][:2]
        if float("0."+dec_part) > 0.49:
            return int(x_parts[0])+1
        else:
            return int(x_parts[0])

def rounder(x, pos=0):
    if "." in str(x):
        is_neg = False
        val_add  = 1
        if "-" in str(x):
            val_add  = -1
            is_neg = True
        temp_x = str(x)
        dec_part = temp_x.split(".")
        dec_parts = list(dec_part[-1])
        add_one = False
        new_dec = []
        pos_set = pos
        if pos <= 0:
            pos_set = 1
            
        for i, c in enumerate(reversed(dec_parts)):
            c_int = int(c)
            if len(dec_parts) - pos_set <= i:
                if add_one:
                    add_one = False
                    c_int += 1
                new_dec.insert(0, str(c_int))
            else:
                if add_one:
                    add_one = False
                    c_int += 1
                    
                if c_int >= 5:
                    add_one = True
            
        new_x = 0  
        if len(new_dec):
            if pos <= 0:
                if int(new_dec[0]) >= 5:
                    new_x = int(dec_part[0]) + val_add
                else:
                    new_x = int(dec_part[0])
            else:
                checked_new_dec = []
                add = False
                
                for c in reversed(new_dec):
                    new_val = int(c)
                    if add:
                        new_val += 1
                        add = False
                        
                    if new_val >= 10:
                        add = True
                        checked_new_dec.insert(0,"0")
                    else:
                        checked_new_dec.insert(0,str(new_val))
                        
                whole_val = int(dec_part[0])
                if add:
                    whole_val += 1
                if is_neg:
                    if "-" not in str(whole_val):
                        new_x = float("-" + str(whole_val) + "." + ''.join(checked_new_dec))
                    else:
                        new_x = float(str(whole_val) + "." + ''.join(checked_new_dec))
                else:
                    new_x = float(str(whole_val) + "." + ''.join(checked_new_dec))
        else:
            if add_one:
                new_x = int(dec_part[0]) + val_add
            else:
                new_x = int(dec_part[0])
                
        return new_x
    else:
        return int(x)
    
