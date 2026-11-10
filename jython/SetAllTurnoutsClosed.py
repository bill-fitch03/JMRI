# Sample script to set all un-CLOSED turnouts to CLOSED
#
# After this script is turn, all the Turnouts defined in JMRI
# should be in the CLOSED state.
#
# Note that some "Turnouts" may actually drive other things on the layout,
# such as signal heads. This script should be run _before_ anything that
# sets those.
#
# Part of the JMRI distribution

# This script kicks off an independent series of actions that will take some time to 
# complete once the script itself completes.  If you are running this script as a 
# startup action, you might need to include a pause startup action before you run any
# additional scripts later.

import jmri

class SetAllTurnoutsClosed(jmri.jmrit.automat.AbstractAutomaton) :
        # handle() is called just once when it returns false.
        def handle(self):
            toCnt = 0
            chgCnt = 0

            excluded = set()

            for editor in jmri.InstanceManager.getDefault(jmri.jmrit.display.EditorManager).getAll():
                if isinstance(editor,
                              jmri.jmrit.display.layoutEditor.LayoutEditor):

                    for tt in editor.getLayoutTurntables():
                        for i in range(1,tt.getRayTrackList().size()):
                            turnout = tt.getRayTurnout(i)
                            excluded.add(turnout)

                    for tr in editor.getLayoutTraversers():
                        for i in range(1,tr.getSlotList().size()):
                            turnout = tr.getSlotTurnout(i)
                            excluded.add(turnout)#

            # loop thru all defined turnouts
            print "Starting to set turnouts in UNKNOWN state to CLOSED"
            for to in turnouts.getNamedBeanSet():

                if to in excluded:
                    continue
                toCnt += 1
                cs = to.getState()
                if (cs == UNKNOWN) :
                    chgCnt += 1
                    to.setState(CLOSED)
                    self.waitMsec(100) # pause for 1/10 second between commands
            print str(toCnt) + " turnouts checked, " + str(chgCnt) + " found in UNKNOWN state and changed to CLOSED"
            return False

SetAllTurnoutsClosed().start()



