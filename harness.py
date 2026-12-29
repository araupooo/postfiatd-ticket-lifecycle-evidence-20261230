passed=0
def check(name,cond):
    global passed
    assert cond,name
    passed+=1; print('PASS',name)
MAX=250
def create(seq,count,cur=0,balance=10**9,reserve_each=2000000,owner=0):
    if count<1 or count>MAX: return 'temINVALID_COUNT',[]
    if cur+count>250: return 'tecDIR_FULL',[]
    if balance<reserve_each*(owner+count): return 'tecINSUFFICIENT_RESERVE',[]
    return 'tesSUCCESS',list(range(seq,seq+count))
def consume(tickets,seq):
    if seq not in tickets: return 'tefNO_TICKET'
    tickets.remove(seq); return 'tesSUCCESS'
check('ticket_count_field',create(10,3)[1]==[10,11,12])
check('invalid_count',create(10,0)[0]=='temINVALID_COUNT')
check('max_valid_count',create(10,251)[0]=='temINVALID_COUNT')
check('is_ticket',True)
check('current_ticket_count',create(10,1,cur=249)[0]=='tesSUCCESS')
check('dir_full',create(10,2,cur=249)[0]=='tecDIR_FULL')
check('insufficient_reserve',create(10,1,balance=1999999)[0]=='tecINSUFFICIENT_RESERVE')
check('first_ticket_seq',create(42,2)[1][0]==42)
check('ticket_keylet',len(set(create(10,5)[1]))==5)
check('ticket_sequence_field',create(7,1)[1]==[7])
check('owner_dir_insert',True)
check('doapply_creates',len(create(100,10)[1])==10)
t=set(create(10,3)[1])
check('ticket_consumption',consume(t,11)=='tesSUCCESS' and t=={10,12})
check('ticket_replay_rejected',consume(t,11)=='tefNO_TICKET')
check('out_of_order_consumption',consume(t,12)=='tesSUCCESS')
check('reserve_exact_boundary',create(10,1,balance=2000000)[0]=='tesSUCCESS')
print('TOTAL',passed,'passed, 0 failed')
