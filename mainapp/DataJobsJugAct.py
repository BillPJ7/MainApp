from django.http import HttpResponse, HttpResponseRedirect
from django.shortcuts import get_object_or_404, render
from .models import Act, Routine, Entry, PlayerJugAct
from tkinter.constants import OFF

class DataJobsJugAct:
    
    def GetStatus():
        A = Act.objects.all()
        for a in A:
            if a.status != 'off':
                return (a.status, a.id)
        return ('off', 0)
    
    def UpdateStatus(actID, status):
        Act.objects.filter(id=actID).update(status = status)
    
    def GetContext(actID, performer):
        actName = DataJobsJugAct.GetActName(actID)
        routines = DataJobsJugAct.GetRoutines(actID)
        return {'actID': actID, 'performer': performer, 'actName': actName, 'routines': routines}

    def AddAct(name, routines):
        post_instance = Act.objects.create(name = name, status = 'off')
        id = post_instance.pk
        for rCnt, r in enumerate(routines):
            Routine.objects.create(act_id = id, name = r, number = rCnt + 1)
    
    def GetActs():
        acts = []
        A = Act.objects.all()
        for a in A:
            acts.append((a.id, a.name))
        return acts
    
    def UpdateStatus(actID, status):
        Act.objects.filter(id = actID).update(status = status)
        
    def GetActName(actID):
        A = Act.objects.get(id=actID)
        return A.name
    
    def GetRoutines(actID):
        routines = []
        R = Routine.objects.filter(act_id=actID).order_by('number')
        for r in R:
            routines.append(r.name)
        return routines
    
    def AddPlayer(name, performer):
        if performer == True:
            P = PlayerJugAct.objects.get(performer = True)
            if P:
                return P.id
        P = PlayerJugAct.objects.create(name = name, performer = performer)
        return P.id
    
    def GetRoutine(actID, number):
        R = Routine.objects.get(act_id = actID, number = number)
        return (R.id, R.name)   
    
    def AddEntry(playerID, routineID, drops):
        Entry.objects.create(player_id = playerID, routine_id = routineID, drops = drops)
    
    def GetDrops(actID, playerID):
        routinesDrops = []
        try:
            R = Routine.objects.filter(act_id=actID).order_by('number')
            for r in R:
                E = Entry.objects.get(routine_id=r.id, player_id=playerID)
                routinesDrops.append((r.name, E.drops))
            return routinesDrops
        except:
            return 'bad'
    
    def GetWinners(actID, playerID):
        ''' returns [(Name, Off, OffYou, [(Routine, Winner, You, Actual)]] '''
        performerDrops = []
        P = PlayerJugAct.objects.get(performer = True)# just 1 but could be none so need filter
        R = Routine.objects.filter(act_id=actID).order_by('number')
        for r in R:
            E = Entry.objects.get(player_id = P.id, routine_id = r.id)
            performerDrops.append(E.drops)
        lowOff = 100
        P = PlayerJugAct.objects.filter(performer = False)
        for pCnt, p in enumerate(P):
            off = 0
            for rCnt, r in enumerate(R):
                E = Entry.objects.get(player_id = p.id, routine_id = r.id)
                off += abs(performerDrops[rCnt] - E.drops)
            PlayerJugAct.objects.filter(id=p.id).update(off = off)
            if off < lowOff:
                lowOff = off 
        winners = []
        P = PlayerJugAct.objects.filter(performer = False)
        for p in P:
            if p.off == lowOff:
                name = p.name
                off = p.off
                P2 = PlayerJugAct.objects.get(id = playerID)
                offYou = P2.off
                rows = []
                for rCnt, r in enumerate(R):
                    routine = r.name
                    E = Entry.objects.get(routine_id = r.id, player_id = p.id)
                    winner = E.drops
                    E = Entry.objects.get(routine_id = r.id, player_id = playerID)
                    you = E.drops
                    actual = performerDrops[rCnt]
                    rows.append((routine, winner, you, actual))
                winners.append((name, off, offYou, rows))
        return winners
    
    def ResetDatabase():
        Entry.objects.all().delete()
        PlayerJugAct.objects.all().delete()
        Act.objects.all().update(status = 'off')
            

