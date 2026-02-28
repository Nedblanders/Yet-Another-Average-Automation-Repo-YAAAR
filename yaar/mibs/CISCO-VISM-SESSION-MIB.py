# SNMP MIB module (CISCO-VISM-SESSION-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VISM-SESSION-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:13:05 2026
# On host DESKTOP-8D68KPO platform Windows version 11 by user carso
# Using Python version 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)]

if 'mibBuilder' not in globals():
    import sys

    sys.stderr.write(__doc__)
    sys.exit(1)

# Import base ASN.1 objects even if this MIB does not use it

(Integer,
 OctetString,
 ObjectIdentifier) = mibBuilder.importSymbols(
    "ASN1",
    "Integer",
    "OctetString",
    "ObjectIdentifier")

(NamedValues,) = mibBuilder.importSymbols(
    "ASN1-ENUMERATION",
    "NamedValues")
(ConstraintsIntersection,
 ConstraintsUnion,
 SingleValueConstraint,
 ValueRangeConstraint,
 ValueSizeConstraint) = mibBuilder.importSymbols(
    "ASN1-REFINEMENT",
    "ConstraintsIntersection",
    "ConstraintsUnion",
    "SingleValueConstraint",
    "ValueRangeConstraint",
    "ValueSizeConstraint")

# Import SMI symbols from the MIBs this MIB depends on

(voice,) = mibBuilder.importSymbols(
    "BASIS-MIB",
    "voice")

(ciscoWan,) = mibBuilder.importSymbols(
    "CISCOWAN-SMI",
    "ciscoWan")

(ModuleCompliance,
 NotificationGroup,
 ObjectGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "ModuleCompliance",
    "NotificationGroup",
    "ObjectGroup")

(Bits,
 Counter32,
 Counter64,
 Gauge32,
 Integer32,
 IpAddress,
 ModuleIdentity,
 MibIdentifier,
 NotificationType,
 ObjectIdentity,
 MibScalar,
 MibTable,
 MibTableRow,
 MibTableColumn,
 TimeTicks,
 Unsigned32,
 iso) = mibBuilder.importSymbols(
    "SNMPv2-SMI",
    "Bits",
    "Counter32",
    "Counter64",
    "Gauge32",
    "Integer32",
    "IpAddress",
    "ModuleIdentity",
    "MibIdentifier",
    "NotificationType",
    "ObjectIdentity",
    "MibScalar",
    "MibTable",
    "MibTableRow",
    "MibTableColumn",
    "TimeTicks",
    "Unsigned32",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVismSessionMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 95)
)
if mibBuilder.loadTexts:
    ciscoVismSessionMIB.setRevisions(
        ("2004-02-26 00:00",
         "2003-07-17 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVismSessionMIB.setLastUpdated("200402260000Z")
if mibBuilder.loadTexts:
    ciscoVismSessionMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVismSessionMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    ciscoVismSessionMIB.setDescription("The MIB module contain the RUDP session parameter. The relationship between session set, session group and RUDP session is that: For fault tolerant case each session set contains two groups. Each group connects to one MGC(Media Gateway Controller), One active, one standby. If one MGC fails, the other MGC will inform the session mamager to switch over. If the set configuration is non-fault tolerant, each set contains one group. Each session group contains upto four RUDP sessions. Session set is explicitly created first, then session group can be created in this set. After session group is created, session can be created in the group. For deletion, session has to be deleted first. However, the last session can not be deleted if there is still LAPD(Link Access Procedure on the D-channel) entry. A group can only be deleted if there is no more session in it. Session set will be deleted when the last group in the set has been deleted. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_VismSessionGrp_ObjectIdentity = ObjectIdentity
vismSessionGrp = _VismSessionGrp_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11)
)
_VismSessionSetTable_Object = MibTable
vismSessionSetTable = _VismSessionSetTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1)
)
if mibBuilder.loadTexts:
    vismSessionSetTable.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetTable.setDescription("The vismSessionSetTable has entries for a collection of session group. Each entry provides connectivity to a different MGC. ")
_VismSessionSetEntry_Object = MibTableRow
vismSessionSetEntry = _VismSessionSetEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1)
)
vismSessionSetEntry.setIndexNames(
    (0, "CISCO-VISM-SESSION-MIB", "vismSessionSetNum"),
)
if mibBuilder.loadTexts:
    vismSessionSetEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetEntry.setDescription("An entry for vismSessionSetTable.")


class _VismSessionSetNum_Type(Integer32):
    """Custom type vismSessionSetNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismSessionSetNum_Type.__name__ = "Integer32"
_VismSessionSetNum_Object = MibTableColumn
vismSessionSetNum = _VismSessionSetNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 1),
    _VismSessionSetNum_Type()
)
vismSessionSetNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetNum.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetNum.setDescription("An arbitrary index that uniquely identifies a session set. ")


class _VismSessionSetRowStatus_Type(Integer32):
    """Custom type vismSessionSetRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("createAndGo", 4),
          ("destroy", 6))
    )


_VismSessionSetRowStatus_Type.__name__ = "Integer32"
_VismSessionSetRowStatus_Object = MibTableColumn
vismSessionSetRowStatus = _VismSessionSetRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 2),
    _VismSessionSetRowStatus_Type()
)
vismSessionSetRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSessionSetRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetRowStatus.setDescription("This variable is used to allow add or delete a session set. 'active': This state indicates that the session set is available for use by the managed device; 'createAndGo': Use this to add an entry in this table. `destroy': the status supplied by a management station wishing to delete all of the instances associated with this session group. Deletion of a set is not allowed if there is still group in this set. ")


class _VismSessionSetState_Type(Integer32):
    """Custom type vismSessionSetState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("oos", 2),
          ("activeIs", 3),
          ("standbyIs", 4),
          ("fullIs", 5),
          ("unknown", 6))
    )


_VismSessionSetState_Type.__name__ = "Integer32"
_VismSessionSetState_Object = MibTableColumn
vismSessionSetState = _VismSessionSetState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 3),
    _VismSessionSetState_Type()
)
vismSessionSetState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetState.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetState.setDescription("When an entry in vismSessionSetTable is created and no group has been added to this set yet or group has been created in this set but no session has been added yet the set state is 'idle'. After a group has been created in this set and one session has been added to the group the set state becomes 'oos',i.e, out of service. After successfully open socket and the session has sent START message to MGC, the state of the set will be changed based on whether this set is fault tolerant(FT) or none fault tolerant(NFT) specify in vismSessionSetFaultTolerant. In NFT case the set state becomes 'activeIs'. In FT case, if one session from a group received an active message from MGC and no standby message received from a session in the other group, the state of the set will change to 'activeIs'. On the other hand, if at least one session from a group received standby message from MGC and no other session from the other group received active message then the set state is transferred to 'standbyIs'. The set becomes 'fullIs' when at least one session from one group receives active message and at least one session from the other group receives standby message. 'unknown' is a state other than the above states. ")


class _VismSessionSetTotalGrps_Type(Integer32):
    """Custom type vismSessionSetTotalGrps based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismSessionSetTotalGrps_Type.__name__ = "Integer32"
_VismSessionSetTotalGrps_Object = MibTableColumn
vismSessionSetTotalGrps = _VismSessionSetTotalGrps_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 4),
    _VismSessionSetTotalGrps_Type()
)
vismSessionSetTotalGrps.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetTotalGrps.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetTotalGrps.setDescription("The current number of session groups in the session set. ")


class _VismSessionSetActiveGrp_Type(Integer32):
    """Custom type vismSessionSetActiveGrp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismSessionSetActiveGrp_Type.__name__ = "Integer32"
_VismSessionSetActiveGrp_Object = MibTableColumn
vismSessionSetActiveGrp = _VismSessionSetActiveGrp_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 5),
    _VismSessionSetActiveGrp_Type()
)
vismSessionSetActiveGrp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetActiveGrp.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetActiveGrp.setDescription("This is the current group number in active state.")
_VismSessionSetSwitchFails_Type = Counter32
_VismSessionSetSwitchFails_Object = MibTableColumn
vismSessionSetSwitchFails = _VismSessionSetSwitchFails_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 6),
    _VismSessionSetSwitchFails_Type()
)
vismSessionSetSwitchFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetSwitchFails.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetSwitchFails.setDescription("The accumulated number of failed attempts to 'switch' between session groups in this session set. ")
_VismSessionSetSwitchSuccesses_Type = Counter32
_VismSessionSetSwitchSuccesses_Object = MibTableColumn
vismSessionSetSwitchSuccesses = _VismSessionSetSwitchSuccesses_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 7),
    _VismSessionSetSwitchSuccesses_Type()
)
vismSessionSetSwitchSuccesses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionSetSwitchSuccesses.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetSwitchSuccesses.setDescription("The accumulated number of successful attempts to 'switch' between session groups in this session set. ")
_VismSessionSetFaultTolerant_Type = TruthValue
_VismSessionSetFaultTolerant_Object = MibTableColumn
vismSessionSetFaultTolerant = _VismSessionSetFaultTolerant_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 1, 1, 8),
    _VismSessionSetFaultTolerant_Type()
)
vismSessionSetFaultTolerant.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSessionSetFaultTolerant.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionSetFaultTolerant.setDescription("This object indicates whether the set configuration is fault tolerant, 'true(1)' indicate fault tolerant and 'false(2)' non fault tolerant. If the set is fault tolerant then there can be two groups in this set. If the set is non fault tolerant then only one group can be added in this set. Once the entry is created this object cannot be modified. ")
_VismSessionGrpTable_Object = MibTable
vismSessionGrpTable = _VismSessionGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2)
)
if mibBuilder.loadTexts:
    vismSessionGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpTable.setDescription("This table has entries for a collection of sessions. ")
_VismSessionGrpEntry_Object = MibTableRow
vismSessionGrpEntry = _VismSessionGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1)
)
vismSessionGrpEntry.setIndexNames(
    (0, "CISCO-VISM-SESSION-MIB", "vismSessionGrpNum"),
)
if mibBuilder.loadTexts:
    vismSessionGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpEntry.setDescription("An entry for vismSessionGrpTable.")


class _VismSessionGrpNum_Type(Integer32):
    """Custom type vismSessionGrpNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismSessionGrpNum_Type.__name__ = "Integer32"
_VismSessionGrpNum_Object = MibTableColumn
vismSessionGrpNum = _VismSessionGrpNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 1),
    _VismSessionGrpNum_Type()
)
vismSessionGrpNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpNum.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpNum.setDescription("An arbitrary index that uniquely identifies a session group. ")


class _VismSessionGrpSetNum_Type(Integer32):
    """Custom type vismSessionGrpSetNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismSessionGrpSetNum_Type.__name__ = "Integer32"
_VismSessionGrpSetNum_Object = MibTableColumn
vismSessionGrpSetNum = _VismSessionGrpSetNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 2),
    _VismSessionGrpSetNum_Type()
)
vismSessionGrpSetNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSessionGrpSetNum.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpSetNum.setDescription("This object identify session set number to which this session Group belongs. Once the entry is created this object cannot be modified. The same session set can only be assigned to two different session groups. ")


class _VismSessionGrpRowStatus_Type(Integer32):
    """Custom type vismSessionGrpRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("createAndGo", 4),
          ("destroy", 6))
    )


_VismSessionGrpRowStatus_Type.__name__ = "Integer32"
_VismSessionGrpRowStatus_Object = MibTableColumn
vismSessionGrpRowStatus = _VismSessionGrpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 3),
    _VismSessionGrpRowStatus_Type()
)
vismSessionGrpRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSessionGrpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpRowStatus.setDescription("This variable allows to add or delete an entry in this table. 'createAndGo': Use this to add an entry in this table. vismSessionGrpSetNum and vismSessionGrpMgcName are required to add an entry. Before adding the session group, The session set should already be created. 'active': This state indicates that the session group is available for use by the managed device; `destroy': the status supplied by a management station wishing to delete all of the instances associated with this session group. ")


class _VismSessionGrpState_Type(Integer32):
    """Custom type vismSessionGrpState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("idle", 1),
          ("oos", 2),
          ("is", 3),
          ("unknown", 4))
    )


_VismSessionGrpState_Type.__name__ = "Integer32"
_VismSessionGrpState_Object = MibTableColumn
vismSessionGrpState = _VismSessionGrpState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 4),
    _VismSessionGrpState_Type()
)
vismSessionGrpState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpState.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpState.setDescription("This object indicates the operational state of the session group. The possible operational states are as follows: 'idle': This is the initial state. 'oos' : Out of service state. when a session group has been created the state of the session group becomes 'oos' or when all sessions belonging to this group are deleted, session group state becomes 'oos' 'is': In service state. After at least one session has been added to the group, socket has been successfully set up and the session has sent a START message to MGC the group state changes to 'is'. 'unknown': This is the state other than the above states. ")


class _VismSessionGrpCurrSession_Type(Integer32):
    """Custom type vismSessionGrpCurrSession based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismSessionGrpCurrSession_Type.__name__ = "Integer32"
_VismSessionGrpCurrSession_Object = MibTableColumn
vismSessionGrpCurrSession = _VismSessionGrpCurrSession_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 5),
    _VismSessionGrpCurrSession_Type()
)
vismSessionGrpCurrSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpCurrSession.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpCurrSession.setDescription("This object indicates the current session that is open to communication with MGC. There is only one active session per session group. ")


class _VismSessionGrpTotalSessions_Type(Integer32):
    """Custom type vismSessionGrpTotalSessions based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismSessionGrpTotalSessions_Type.__name__ = "Integer32"
_VismSessionGrpTotalSessions_Object = MibTableColumn
vismSessionGrpTotalSessions = _VismSessionGrpTotalSessions_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 6),
    _VismSessionGrpTotalSessions_Type()
)
vismSessionGrpTotalSessions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpTotalSessions.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpTotalSessions.setDescription("The current number of sessions that are configured in the session group. ")
_VismSessionGrpSwitchFails_Type = Counter32
_VismSessionGrpSwitchFails_Object = MibTableColumn
vismSessionGrpSwitchFails = _VismSessionGrpSwitchFails_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 7),
    _VismSessionGrpSwitchFails_Type()
)
vismSessionGrpSwitchFails.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpSwitchFails.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpSwitchFails.setDescription("The accumulated number of failed attempts to 'switch' between sessions in this group. ")
_VismSessionGrpSwitchSuccesses_Type = Counter32
_VismSessionGrpSwitchSuccesses_Object = MibTableColumn
vismSessionGrpSwitchSuccesses = _VismSessionGrpSwitchSuccesses_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 8),
    _VismSessionGrpSwitchSuccesses_Type()
)
vismSessionGrpSwitchSuccesses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismSessionGrpSwitchSuccesses.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpSwitchSuccesses.setDescription("The accumulated number of successful attempts to 'switch' between sessions in this group. ")


class _VismSessionGrpMgcName_Type(DisplayString):
    """Custom type vismSessionGrpMgcName based on DisplayString"""
    subtypeSpec = DisplayString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_VismSessionGrpMgcName_Type.__name__ = "DisplayString"
_VismSessionGrpMgcName_Object = MibTableColumn
vismSessionGrpMgcName = _VismSessionGrpMgcName_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 2, 1, 9),
    _VismSessionGrpMgcName_Type()
)
vismSessionGrpMgcName.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismSessionGrpMgcName.setStatus("current")
if mibBuilder.loadTexts:
    vismSessionGrpMgcName.setDescription("This denotes the name of the MGC. This corresponds to a domain name under which the MGC could also be registered in a DNS(Domain Named System). Once this entry becomes active, this value may not be modified. ")
_VismRudpSessionCnfTable_Object = MibTable
vismRudpSessionCnfTable = _VismRudpSessionCnfTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3)
)
if mibBuilder.loadTexts:
    vismRudpSessionCnfTable.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionCnfTable.setDescription("This table has entries of sessions, which are the connection between MGC and a gateway. A session is identified by a local IP address, port, remote IP address and remote port. The combination of these four numbers has to be unique to identify one session. This table also maintains the configuration for every session. ")
_VismRudpSessionCnfEntry_Object = MibTableRow
vismRudpSessionCnfEntry = _VismRudpSessionCnfEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1)
)
vismRudpSessionCnfEntry.setIndexNames(
    (0, "CISCO-VISM-SESSION-MIB", "vismRudpSessionNum"),
)
if mibBuilder.loadTexts:
    vismRudpSessionCnfEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionCnfEntry.setDescription("An entry for vismSessionCnfEntry.")


class _VismRudpSessionNum_Type(Integer32):
    """Custom type vismRudpSessionNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismRudpSessionNum_Type.__name__ = "Integer32"
_VismRudpSessionNum_Object = MibTableColumn
vismRudpSessionNum = _VismRudpSessionNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 1),
    _VismRudpSessionNum_Type()
)
vismRudpSessionNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionNum.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionNum.setDescription("An arbitrary index that uniquely identifies a session. ")


class _VismRudpSessionGrpNum_Type(Integer32):
    """Custom type vismRudpSessionGrpNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismRudpSessionGrpNum_Type.__name__ = "Integer32"
_VismRudpSessionGrpNum_Object = MibTableColumn
vismRudpSessionGrpNum = _VismRudpSessionGrpNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 2),
    _VismRudpSessionGrpNum_Type()
)
vismRudpSessionGrpNum.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionGrpNum.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionGrpNum.setDescription("This indicates the session group that this session belongs to. Once the entry is created, it cannot be modified. ")


class _VismRudpSessionCnfRowStatus_Type(Integer32):
    """Custom type vismRudpSessionCnfRowStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              4,
              6)
        )
    )
    namedValues = NamedValues(
        *(("active", 1),
          ("createAndGo", 4),
          ("destroy", 6))
    )


_VismRudpSessionCnfRowStatus_Type.__name__ = "Integer32"
_VismRudpSessionCnfRowStatus_Object = MibTableColumn
vismRudpSessionCnfRowStatus = _VismRudpSessionCnfRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 3),
    _VismRudpSessionCnfRowStatus_Type()
)
vismRudpSessionCnfRowStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionCnfRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionCnfRowStatus.setDescription("This variable allows the user to add or delete the entry for this table. 'createAndGo': Use this to add a RUDP session in this table. RUDP vismRudpSessionNum, vismRudpSessionGrpNum, vismRudpSessionPriority, vismRudpSessionLocalPort and vismRudpSessionRmtPort are required while creating an entry for PRI(Primary Rate Interface) Backhaul. On the other hand RUDP vismRudpSessionNum, vismRudpSessionLocalPort, vismRudpSessionRmtPort, remote IP and RUDP session type are required for LAPD Trunking. 'active': This state indicates that the session is available for use by the managed device; 'destroy': Use this to delete an RUDP session from this table. Only RUDP session number is needed for deleting. The last session shall not be deleted if there are still active LAPD entries. ")


class _VismRudpSessionPriority_Type(Integer32):
    """Custom type vismRudpSessionPriority based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismRudpSessionPriority_Type.__name__ = "Integer32"
_VismRudpSessionPriority_Object = MibTableColumn
vismRudpSessionPriority = _VismRudpSessionPriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 4),
    _VismRudpSessionPriority_Type()
)
vismRudpSessionPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionPriority.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionPriority.setDescription("This object specifies the RUDP session priority for this session. Once a session has been added it can not be modified. When a session fails it indicates which session the session manager should try to bring active. A lower number means higher priority. ")


class _VismRudpSessionState_Type(Integer32):
    """Custom type vismRudpSessionState based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("oos", 1),
          ("is", 2),
          ("unknown", 3))
    )


_VismRudpSessionState_Type.__name__ = "Integer32"
_VismRudpSessionState_Object = MibTableColumn
vismRudpSessionState = _VismRudpSessionState_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 5),
    _VismRudpSessionState_Type()
)
vismRudpSessionState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionState.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionState.setDescription("This object indicates the current session operational state. The possible operational states are as follows: 'oos': Out of service state. This is the initial state when a RUDP session is created. 'is' : In service state. When a channel has been created between gateway and MGC and gateway has sent Start message the state of the session changes to 'is'. If the communication is lost between GW (gateway) and the MGC, the state of this session becomes 'oos'. 'unknown': This is the state other than the above states. ")


class _VismRudpSessionCurrSession_Type(Integer32):
    """Custom type vismRudpSessionCurrSession based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_VismRudpSessionCurrSession_Type.__name__ = "Integer32"
_VismRudpSessionCurrSession_Object = MibTableColumn
vismRudpSessionCurrSession = _VismRudpSessionCurrSession_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 6),
    _VismRudpSessionCurrSession_Type()
)
vismRudpSessionCurrSession.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionCurrSession.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionCurrSession.setDescription("This object indicates which session has got active message from MGC. The session manager will always try to bring the first added session to active. If the current active session fails the state of this session is changed to 'oos' through vismRudpSessionState and the session manager will try to bring the 'primary-is' session with highest priority identify by the object vismRudpSessionPriority among the rest of sessions in this group to active. ")
_VismRudpSessionLocalIp_Type = IpAddress
_VismRudpSessionLocalIp_Object = MibTableColumn
vismRudpSessionLocalIp = _VismRudpSessionLocalIp_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 7),
    _VismRudpSessionLocalIp_Type()
)
vismRudpSessionLocalIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionLocalIp.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionLocalIp.setDescription("The IP address of XGCP gateway.")


class _VismRudpSessionLocalPort_Type(Integer32):
    """Custom type vismRudpSessionLocalPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1124, 65535),
    )


_VismRudpSessionLocalPort_Type.__name__ = "Integer32"
_VismRudpSessionLocalPort_Object = MibTableColumn
vismRudpSessionLocalPort = _VismRudpSessionLocalPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 8),
    _VismRudpSessionLocalPort_Type()
)
vismRudpSessionLocalPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionLocalPort.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionLocalPort.setDescription("The port number of XGCP gateway for this session. It can be modified after creation. This port number should be unique across other sessions and XGCP/SRCP(Simple Resource Coordination Protocol). ")
_VismRudpSessionRmtIp_Type = IpAddress
_VismRudpSessionRmtIp_Object = MibTableColumn
vismRudpSessionRmtIp = _VismRudpSessionRmtIp_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 9),
    _VismRudpSessionRmtIp_Type()
)
vismRudpSessionRmtIp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRmtIp.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRmtIp.setDescription("This is the IP address of the MGC. It is resolved by using vismSessionGrpMgcName in vismSessionGrpTable. ")


class _VismRudpSessionRmtPort_Type(Integer32):
    """Custom type vismRudpSessionRmtPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1124, 65535),
    )


_VismRudpSessionRmtPort_Type.__name__ = "Integer32"
_VismRudpSessionRmtPort_Object = MibTableColumn
vismRudpSessionRmtPort = _VismRudpSessionRmtPort_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 10),
    _VismRudpSessionRmtPort_Type()
)
vismRudpSessionRmtPort.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionRmtPort.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRmtPort.setDescription("The port number of MGC for this session. It can be modified after creation. This port number should be unique across other sessions and XGCP/SRCP. ")


class _VismRudpSessionMaxWindow_Type(Integer32):
    """Custom type vismRudpSessionMaxWindow based on Integer32"""
    defaultValue = 32

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 64),
    )


_VismRudpSessionMaxWindow_Type.__name__ = "Integer32"
_VismRudpSessionMaxWindow_Object = MibTableColumn
vismRudpSessionMaxWindow = _VismRudpSessionMaxWindow_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 11),
    _VismRudpSessionMaxWindow_Type()
)
vismRudpSessionMaxWindow.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxWindow.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxWindow.setDescription("This object is the maximum number of segments that should be sent without getting an acknowledgment, i.e. the maximum size of the receive window in segments. This is used for flow control. ")


class _VismRudpSessionSyncAttempts_Type(Integer32):
    """Custom type vismRudpSessionSyncAttempts based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 32),
    )


_VismRudpSessionSyncAttempts_Type.__name__ = "Integer32"
_VismRudpSessionSyncAttempts_Object = MibTableColumn
vismRudpSessionSyncAttempts = _VismRudpSessionSyncAttempts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 12),
    _VismRudpSessionSyncAttempts_Type()
)
vismRudpSessionSyncAttempts.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionSyncAttempts.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionSyncAttempts.setDescription("Maximum number of attempts to synchronize with other side (MGC). This object can be modified after a session is created. ")


class _VismRudpSessionMaxSegSize_Type(Integer32):
    """Custom type vismRudpSessionMaxSegSize based on Integer32"""
    defaultValue = 384

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(30, 65535),
    )


_VismRudpSessionMaxSegSize_Type.__name__ = "Integer32"
_VismRudpSessionMaxSegSize_Object = MibTableColumn
vismRudpSessionMaxSegSize = _VismRudpSessionMaxSegSize_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 13),
    _VismRudpSessionMaxSegSize_Type()
)
vismRudpSessionMaxSegSize.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxSegSize.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxSegSize.setUnits("bytes")
if mibBuilder.loadTexts:
    vismRudpSessionMaxSegSize.setDescription("The maximum number of octets that can be received by the peer sending the SYN segment. ")


class _VismRudpSessionMaxAutoReset_Type(Integer32):
    """Custom type vismRudpSessionMaxAutoReset based on Integer32"""
    defaultValue = 5

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismRudpSessionMaxAutoReset_Type.__name__ = "Integer32"
_VismRudpSessionMaxAutoReset_Object = MibTableColumn
vismRudpSessionMaxAutoReset = _VismRudpSessionMaxAutoReset_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 14),
    _VismRudpSessionMaxAutoReset_Type()
)
vismRudpSessionMaxAutoReset.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxAutoReset.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxAutoReset.setDescription("The maximum number of consecutive auto reset that will be performed before a connection is reset. A value 0 indicates that an auto reset will not be attempted, the connection will be reset immediately if an auto reset condition occurs. ")


class _VismRudpSessionRetransTmout_Type(Integer32):
    """Custom type vismRudpSessionRetransTmout based on Integer32"""
    defaultValue = 600

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 65535),
    )


_VismRudpSessionRetransTmout_Type.__name__ = "Integer32"
_VismRudpSessionRetransTmout_Object = MibTableColumn
vismRudpSessionRetransTmout = _VismRudpSessionRetransTmout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 15),
    _VismRudpSessionRetransTmout_Type()
)
vismRudpSessionRetransTmout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionRetransTmout.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRetransTmout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismRudpSessionRetransTmout.setDescription("The timeout value for retransmission of unacknowledged packets. This is a negotiable parameter, MGC and GW must agree on the same value for this parameter. ")


class _VismRudpSessionMaxRetrans_Type(Integer32):
    """Custom type vismRudpSessionMaxRetrans based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismRudpSessionMaxRetrans_Type.__name__ = "Integer32"
_VismRudpSessionMaxRetrans_Object = MibTableColumn
vismRudpSessionMaxRetrans = _VismRudpSessionMaxRetrans_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 16),
    _VismRudpSessionMaxRetrans_Type()
)
vismRudpSessionMaxRetrans.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxRetrans.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxRetrans.setDescription("The maximum number of times consecutive retransmission will be attempted before the connection is considered broken. A value 0 indicates retransmission should be attempted forever. This is a negotiable parameter, both MGC and GW must agree on the value for this parameter. ")


class _VismRudpSessionMaxCumAck_Type(Integer32):
    """Custom type vismRudpSessionMaxCumAck based on Integer32"""
    defaultValue = 3

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismRudpSessionMaxCumAck_Type.__name__ = "Integer32"
_VismRudpSessionMaxCumAck_Object = MibTableColumn
vismRudpSessionMaxCumAck = _VismRudpSessionMaxCumAck_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 17),
    _VismRudpSessionMaxCumAck_Type()
)
vismRudpSessionMaxCumAck.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxCumAck.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxCumAck.setDescription("This object indicates the maximum number of acknowledgments that will be accumulated before sending an acknowledgment. A value of 0 indicates an acknowledgment segment will be sent immediately when a data, null, or reset segment is received. This is a negotiable parameter between MGC GW and . ")


class _VismRudpSessionCumAckTmout_Type(Integer32):
    """Custom type vismRudpSessionCumAckTmout based on Integer32"""
    defaultValue = 300

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(100, 65535),
    )


_VismRudpSessionCumAckTmout_Type.__name__ = "Integer32"
_VismRudpSessionCumAckTmout_Object = MibTableColumn
vismRudpSessionCumAckTmout = _VismRudpSessionCumAckTmout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 18),
    _VismRudpSessionCumAckTmout_Type()
)
vismRudpSessionCumAckTmout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionCumAckTmout.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionCumAckTmout.setDescription("This object is the timeout value for sending an acknowledgment segment. This value is specified in milliseconds. This parameter should be smaller than vismRudpSessionRetransTmout. This is a negotiable parameter betwen MGC and GW. ")


class _VismRudpSessionMaxOutOfSeq_Type(Integer32):
    """Custom type vismRudpSessionMaxOutOfSeq based on Integer32"""
    defaultValue = 4

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_VismRudpSessionMaxOutOfSeq_Type.__name__ = "Integer32"
_VismRudpSessionMaxOutOfSeq_Object = MibTableColumn
vismRudpSessionMaxOutOfSeq = _VismRudpSessionMaxOutOfSeq_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 19),
    _VismRudpSessionMaxOutOfSeq_Type()
)
vismRudpSessionMaxOutOfSeq.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionMaxOutOfSeq.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionMaxOutOfSeq.setDescription("This object is the maximum number of out of sequence packets that will be accumulated before an EACK(Extended acknowledgement) segment is sent. The EACK segment is used to acknowledge segments received out of sequence. A value of 0 indicates a EACK will be sent immediately if an out of order segment is received. This is a negotiable parameter between MGC and GW. ")


class _VismRudpSessionNullSegTmout_Type(Integer32):
    """Custom type vismRudpSessionNullSegTmout based on Integer32"""
    defaultValue = 2000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismRudpSessionNullSegTmout_Type.__name__ = "Integer32"
_VismRudpSessionNullSegTmout_Object = MibTableColumn
vismRudpSessionNullSegTmout = _VismRudpSessionNullSegTmout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 20),
    _VismRudpSessionNullSegTmout_Type()
)
vismRudpSessionNullSegTmout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionNullSegTmout.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionNullSegTmout.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vismRudpSessionNullSegTmout.setDescription("This object specifies the session idle timeout. When the session idle time reaches this idle timeout value, a null segment will be sent to MGC from this GW. segments. This is a negotiable parameter between MGC and GW. ")


class _VismRudpSessionTransStateTmout_Type(Integer32):
    """Custom type vismRudpSessionTransStateTmout based on Integer32"""
    defaultValue = 2000

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_VismRudpSessionTransStateTmout_Type.__name__ = "Integer32"
_VismRudpSessionTransStateTmout_Object = MibTableColumn
vismRudpSessionTransStateTmout = _VismRudpSessionTransStateTmout_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 21),
    _VismRudpSessionTransStateTmout_Type()
)
vismRudpSessionTransStateTmout.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionTransStateTmout.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionTransStateTmout.setDescription("This object indicates the number of milliseconds to wait for transfer state before an auto reset occurs.The value 0 indicates the connection will be auto-reset immediately and would not be used with redundant links. ")


class _VismRudpSessionType_Type(Integer32):
    """Custom type vismRudpSessionType based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("backhaul", 1),
          ("lapdTrunking", 2))
    )


_VismRudpSessionType_Type.__name__ = "Integer32"
_VismRudpSessionType_Object = MibTableColumn
vismRudpSessionType = _VismRudpSessionType_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 22),
    _VismRudpSessionType_Type()
)
vismRudpSessionType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionType.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionType.setDescription("This object indicates if the session is configured for Trunking or PRI Backhaul. By default the object is set to 'backhaul' and it needs to set to 'lapdTrunking' if LAPD Trunking needs to be done. ")
_VismRudpSessionRmtGwIp_Type = IpAddress
_VismRudpSessionRmtGwIp_Object = MibTableColumn
vismRudpSessionRmtGwIp = _VismRudpSessionRmtGwIp_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 3, 1, 23),
    _VismRudpSessionRmtGwIp_Type()
)
vismRudpSessionRmtGwIp.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vismRudpSessionRmtGwIp.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRmtGwIp.setDescription("This is the IP address of the remote GW. This will be used only for 'lapdTrunking' applications and the vismRudpSessionType must be set to LAPD Trunking. ")
_VismRudpSessionStatTable_Object = MibTable
vismRudpSessionStatTable = _VismRudpSessionStatTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4)
)
if mibBuilder.loadTexts:
    vismRudpSessionStatTable.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionStatTable.setDescription("This table keeps track of state and session-specific counts. It is per session based.")
_VismRudpSessionStatEntry_Object = MibTableRow
vismRudpSessionStatEntry = _VismRudpSessionStatEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1)
)
vismRudpSessionStatEntry.setIndexNames(
    (0, "CISCO-VISM-SESSION-MIB", "vismRudpSessionStatNum"),
)
if mibBuilder.loadTexts:
    vismRudpSessionStatEntry.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionStatEntry.setDescription("An entry for vismSessionStatEntry.")


class _VismRudpSessionStatNum_Type(Integer32):
    """Custom type vismRudpSessionStatNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_VismRudpSessionStatNum_Type.__name__ = "Integer32"
_VismRudpSessionStatNum_Object = MibTableColumn
vismRudpSessionStatNum = _VismRudpSessionStatNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 1),
    _VismRudpSessionStatNum_Type()
)
vismRudpSessionStatNum.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionStatNum.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionStatNum.setDescription("This is the index of vismRudpSessionStatEntry table. It is the same as the index of vismRudpSessionCnfEntry table. ")
_VismRudpSessionAutoResets_Type = Counter32
_VismRudpSessionAutoResets_Object = MibTableColumn
vismRudpSessionAutoResets = _VismRudpSessionAutoResets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 2),
    _VismRudpSessionAutoResets_Type()
)
vismRudpSessionAutoResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionAutoResets.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionAutoResets.setDescription("The accumulated number of soft reset for the session initiated by the XGCP gateway. ")
_VismRudpSessionRcvdAutoResets_Type = Counter32
_VismRudpSessionRcvdAutoResets_Object = MibTableColumn
vismRudpSessionRcvdAutoResets = _VismRudpSessionRcvdAutoResets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 3),
    _VismRudpSessionRcvdAutoResets_Type()
)
vismRudpSessionRcvdAutoResets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdAutoResets.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdAutoResets.setDescription("The accumulated number of auto resets initiated by MGC and received by GW. ")
_VismRudpSessionRcvdInSeqs_Type = Counter32
_VismRudpSessionRcvdInSeqs_Object = MibTableColumn
vismRudpSessionRcvdInSeqs = _VismRudpSessionRcvdInSeqs_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 4),
    _VismRudpSessionRcvdInSeqs_Type()
)
vismRudpSessionRcvdInSeqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdInSeqs.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdInSeqs.setUnits("packets")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdInSeqs.setDescription("The accumulated number of packets received in sequence for the session. ")
_VismRudpSessionRcvdOutSeqs_Type = Counter32
_VismRudpSessionRcvdOutSeqs_Object = MibTableColumn
vismRudpSessionRcvdOutSeqs = _VismRudpSessionRcvdOutSeqs_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 5),
    _VismRudpSessionRcvdOutSeqs_Type()
)
vismRudpSessionRcvdOutSeqs.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdOutSeqs.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdOutSeqs.setUnits("packets")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdOutSeqs.setDescription("The accumulated number of packets received out of sequence. ")
_VismRudpSessionSentPackets_Type = Counter32
_VismRudpSessionSentPackets_Object = MibTableColumn
vismRudpSessionSentPackets = _VismRudpSessionSentPackets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 6),
    _VismRudpSessionSentPackets_Type()
)
vismRudpSessionSentPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionSentPackets.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionSentPackets.setDescription("This is the number of packets sent by GW, including SYN message.")
_VismRudpSessionRcvdPackets_Type = Counter32
_VismRudpSessionRcvdPackets_Object = MibTableColumn
vismRudpSessionRcvdPackets = _VismRudpSessionRcvdPackets_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 7),
    _VismRudpSessionRcvdPackets_Type()
)
vismRudpSessionRcvdPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdPackets.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdPackets.setUnits("packets")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdPackets.setDescription("The accumulated number of packets received by GW including active message. ")
_VismRudpSessionSentBytes_Type = Counter32
_VismRudpSessionSentBytes_Object = MibTableColumn
vismRudpSessionSentBytes = _VismRudpSessionSentBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 8),
    _VismRudpSessionSentBytes_Type()
)
vismRudpSessionSentBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionSentBytes.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionSentBytes.setDescription("This object indicates the number of bytes sent to MGC. ")
_VismRudpSessionRcvdBytes_Type = Counter32
_VismRudpSessionRcvdBytes_Object = MibTableColumn
vismRudpSessionRcvdBytes = _VismRudpSessionRcvdBytes_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 9),
    _VismRudpSessionRcvdBytes_Type()
)
vismRudpSessionRcvdBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdBytes.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRcvdBytes.setDescription("This object keeps track of the number of bytes received from MGC. ")
_VismRudpSessionDataSentPkts_Type = Counter32
_VismRudpSessionDataSentPkts_Object = MibTableColumn
vismRudpSessionDataSentPkts = _VismRudpSessionDataSentPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 10),
    _VismRudpSessionDataSentPkts_Type()
)
vismRudpSessionDataSentPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionDataSentPkts.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionDataSentPkts.setDescription("This object is the number of data packets sent to MGC. ")
_VismRudpSessionDataRcvdPkts_Type = Counter32
_VismRudpSessionDataRcvdPkts_Object = MibTableColumn
vismRudpSessionDataRcvdPkts = _VismRudpSessionDataRcvdPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 11),
    _VismRudpSessionDataRcvdPkts_Type()
)
vismRudpSessionDataRcvdPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionDataRcvdPkts.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionDataRcvdPkts.setDescription("This object is the number of data packets received from MGC. ")
_VismRudpSessionDiscardPkts_Type = Counter32
_VismRudpSessionDiscardPkts_Object = MibTableColumn
vismRudpSessionDiscardPkts = _VismRudpSessionDiscardPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 12),
    _VismRudpSessionDiscardPkts_Type()
)
vismRudpSessionDiscardPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionDiscardPkts.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionDiscardPkts.setDescription("This is the number of packets discarded by GW. ")
_VismRudpSessionRetransPkts_Type = Counter32
_VismRudpSessionRetransPkts_Object = MibTableColumn
vismRudpSessionRetransPkts = _VismRudpSessionRetransPkts_Object(
    (1, 3, 6, 1, 4, 1, 351, 110, 5, 5, 11, 4, 1, 13),
    _VismRudpSessionRetransPkts_Type()
)
vismRudpSessionRetransPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vismRudpSessionRetransPkts.setStatus("current")
if mibBuilder.loadTexts:
    vismRudpSessionRetransPkts.setDescription("This is the number of packets retransmitted by GW. ")
_CiscoVismSessionMIBConformance_ObjectIdentity = ObjectIdentity
ciscoVismSessionMIBConformance = _CiscoVismSessionMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2)
)
_CiscoVismSessionMIBGroups_ObjectIdentity = ObjectIdentity
ciscoVismSessionMIBGroups = _CiscoVismSessionMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 1)
)
_CiscoVismSessionMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoVismSessionMIBCompliances = _CiscoVismSessionMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 2)
)

# Managed Objects groups

ciscoVismSessionSetGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 1, 1)
)
ciscoVismSessionSetGrp.setObjects(
      *(("CISCO-VISM-SESSION-MIB", "vismSessionSetNum"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetRowStatus"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetState"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetTotalGrps"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetActiveGrp"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetSwitchFails"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetSwitchSuccesses"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionSetFaultTolerant"))
)
if mibBuilder.loadTexts:
    ciscoVismSessionSetGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismSessionSetGrp.setDescription("A collection of objects providing session set configuration. ")

ciscoVismSessionGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 1, 2)
)
ciscoVismSessionGrp.setObjects(
      *(("CISCO-VISM-SESSION-MIB", "vismSessionGrpNum"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpSetNum"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpRowStatus"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpState"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpCurrSession"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpTotalSessions"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpSwitchFails"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpSwitchSuccesses"),
        ("CISCO-VISM-SESSION-MIB", "vismSessionGrpMgcName"))
)
if mibBuilder.loadTexts:
    ciscoVismSessionGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismSessionGrp.setDescription("A collection of objects providing session group configuration. ")

ciscoVismRudpSessionGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 1, 3)
)
ciscoVismRudpSessionGrp.setObjects(
      *(("CISCO-VISM-SESSION-MIB", "vismRudpSessionNum"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionGrpNum"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionCnfRowStatus"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionPriority"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionState"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionCurrSession"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionLocalIp"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionLocalPort"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRmtIp"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRmtPort"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxWindow"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionSyncAttempts"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxSegSize"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxAutoReset"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRetransTmout"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxRetrans"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxCumAck"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionCumAckTmout"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionMaxOutOfSeq"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionNullSegTmout"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionTransStateTmout"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionType"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRmtGwIp"))
)
if mibBuilder.loadTexts:
    ciscoVismRudpSessionGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismRudpSessionGrp.setDescription("A collection of objects providing session configuration. ")

ciscoVismRudpSessionStatGrp = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 1, 4)
)
ciscoVismRudpSessionStatGrp.setObjects(
      *(("CISCO-VISM-SESSION-MIB", "vismRudpSessionStatNum"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionAutoResets"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRcvdAutoResets"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRcvdInSeqs"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRcvdOutSeqs"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionSentPackets"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRcvdPackets"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionSentBytes"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRcvdBytes"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionDataSentPkts"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionDataRcvdPkts"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionDiscardPkts"),
        ("CISCO-VISM-SESSION-MIB", "vismRudpSessionRetransPkts"))
)
if mibBuilder.loadTexts:
    ciscoVismRudpSessionStatGrp.setStatus("current")
if mibBuilder.loadTexts:
    ciscoVismRudpSessionStatGrp.setDescription("A collection of objects providing session relayed statistics information. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoVismSessionCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 95, 2, 2, 1)
)
ciscoVismSessionCompliance.setObjects(
      *(("CISCO-VISM-SESSION-MIB", "ciscoVismSessionSetGrp"),
        ("CISCO-VISM-SESSION-MIB", "ciscoVismSessionGrp"),
        ("CISCO-VISM-SESSION-MIB", "ciscoVismRudpSessionGrp"),
        ("CISCO-VISM-SESSION-MIB", "ciscoVismRudpSessionStatGrp"))
)
if mibBuilder.loadTexts:
    ciscoVismSessionCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoVismSessionCompliance.setDescription("The compliance statement for objects related to CISCO-VISM-SESSION-MIB. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VISM-SESSION-MIB",
    **{"vismSessionGrp": vismSessionGrp,
       "vismSessionSetTable": vismSessionSetTable,
       "vismSessionSetEntry": vismSessionSetEntry,
       "vismSessionSetNum": vismSessionSetNum,
       "vismSessionSetRowStatus": vismSessionSetRowStatus,
       "vismSessionSetState": vismSessionSetState,
       "vismSessionSetTotalGrps": vismSessionSetTotalGrps,
       "vismSessionSetActiveGrp": vismSessionSetActiveGrp,
       "vismSessionSetSwitchFails": vismSessionSetSwitchFails,
       "vismSessionSetSwitchSuccesses": vismSessionSetSwitchSuccesses,
       "vismSessionSetFaultTolerant": vismSessionSetFaultTolerant,
       "vismSessionGrpTable": vismSessionGrpTable,
       "vismSessionGrpEntry": vismSessionGrpEntry,
       "vismSessionGrpNum": vismSessionGrpNum,
       "vismSessionGrpSetNum": vismSessionGrpSetNum,
       "vismSessionGrpRowStatus": vismSessionGrpRowStatus,
       "vismSessionGrpState": vismSessionGrpState,
       "vismSessionGrpCurrSession": vismSessionGrpCurrSession,
       "vismSessionGrpTotalSessions": vismSessionGrpTotalSessions,
       "vismSessionGrpSwitchFails": vismSessionGrpSwitchFails,
       "vismSessionGrpSwitchSuccesses": vismSessionGrpSwitchSuccesses,
       "vismSessionGrpMgcName": vismSessionGrpMgcName,
       "vismRudpSessionCnfTable": vismRudpSessionCnfTable,
       "vismRudpSessionCnfEntry": vismRudpSessionCnfEntry,
       "vismRudpSessionNum": vismRudpSessionNum,
       "vismRudpSessionGrpNum": vismRudpSessionGrpNum,
       "vismRudpSessionCnfRowStatus": vismRudpSessionCnfRowStatus,
       "vismRudpSessionPriority": vismRudpSessionPriority,
       "vismRudpSessionState": vismRudpSessionState,
       "vismRudpSessionCurrSession": vismRudpSessionCurrSession,
       "vismRudpSessionLocalIp": vismRudpSessionLocalIp,
       "vismRudpSessionLocalPort": vismRudpSessionLocalPort,
       "vismRudpSessionRmtIp": vismRudpSessionRmtIp,
       "vismRudpSessionRmtPort": vismRudpSessionRmtPort,
       "vismRudpSessionMaxWindow": vismRudpSessionMaxWindow,
       "vismRudpSessionSyncAttempts": vismRudpSessionSyncAttempts,
       "vismRudpSessionMaxSegSize": vismRudpSessionMaxSegSize,
       "vismRudpSessionMaxAutoReset": vismRudpSessionMaxAutoReset,
       "vismRudpSessionRetransTmout": vismRudpSessionRetransTmout,
       "vismRudpSessionMaxRetrans": vismRudpSessionMaxRetrans,
       "vismRudpSessionMaxCumAck": vismRudpSessionMaxCumAck,
       "vismRudpSessionCumAckTmout": vismRudpSessionCumAckTmout,
       "vismRudpSessionMaxOutOfSeq": vismRudpSessionMaxOutOfSeq,
       "vismRudpSessionNullSegTmout": vismRudpSessionNullSegTmout,
       "vismRudpSessionTransStateTmout": vismRudpSessionTransStateTmout,
       "vismRudpSessionType": vismRudpSessionType,
       "vismRudpSessionRmtGwIp": vismRudpSessionRmtGwIp,
       "vismRudpSessionStatTable": vismRudpSessionStatTable,
       "vismRudpSessionStatEntry": vismRudpSessionStatEntry,
       "vismRudpSessionStatNum": vismRudpSessionStatNum,
       "vismRudpSessionAutoResets": vismRudpSessionAutoResets,
       "vismRudpSessionRcvdAutoResets": vismRudpSessionRcvdAutoResets,
       "vismRudpSessionRcvdInSeqs": vismRudpSessionRcvdInSeqs,
       "vismRudpSessionRcvdOutSeqs": vismRudpSessionRcvdOutSeqs,
       "vismRudpSessionSentPackets": vismRudpSessionSentPackets,
       "vismRudpSessionRcvdPackets": vismRudpSessionRcvdPackets,
       "vismRudpSessionSentBytes": vismRudpSessionSentBytes,
       "vismRudpSessionRcvdBytes": vismRudpSessionRcvdBytes,
       "vismRudpSessionDataSentPkts": vismRudpSessionDataSentPkts,
       "vismRudpSessionDataRcvdPkts": vismRudpSessionDataRcvdPkts,
       "vismRudpSessionDiscardPkts": vismRudpSessionDiscardPkts,
       "vismRudpSessionRetransPkts": vismRudpSessionRetransPkts,
       "ciscoVismSessionMIB": ciscoVismSessionMIB,
       "ciscoVismSessionMIBConformance": ciscoVismSessionMIBConformance,
       "ciscoVismSessionMIBGroups": ciscoVismSessionMIBGroups,
       "ciscoVismSessionSetGrp": ciscoVismSessionSetGrp,
       "ciscoVismSessionGrp": ciscoVismSessionGrp,
       "ciscoVismRudpSessionGrp": ciscoVismRudpSessionGrp,
       "ciscoVismRudpSessionStatGrp": ciscoVismRudpSessionStatGrp,
       "ciscoVismSessionMIBCompliances": ciscoVismSessionMIBCompliances,
       "ciscoVismSessionCompliance": ciscoVismSessionCompliance}
)
