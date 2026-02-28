# SNMP MIB module (CISCO-WAN-MGC-REDUN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-WAN-MGC-REDUN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:19:48 2026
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

(mgProtocolNumber,
 mgcNumber) = mibBuilder.importSymbols(
    "CISCO-WAN-MG-MIB",
    "mgProtocolNumber",
    "mgcNumber")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoWanMgcRedunMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22)
)
if mibBuilder.loadTexts:
    ciscoWanMgcRedunMIB.setRevisions(
        ("2004-01-19 00:00",
         "2001-12-26 00:00",
         "2001-07-19 15:00")
    )
if mibBuilder.loadTexts:
    ciscoWanMgcRedunMIB.setLastUpdated("200401190000Z")
if mibBuilder.loadTexts:
    ciscoWanMgcRedunMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoWanMgcRedunMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vism@cisco.com")
if mibBuilder.loadTexts:
    ciscoWanMgcRedunMIB.setDescription("The MIB module for Media Gateways (MGs) to allow multiple Media Gateway Controllers (MGCs) to be configured and managed on the Gateway. MGCs can be group together as part of the same MGC redundancy group. Terms used: CA: Call Agent GW: Gateway MGC: Media Gateway Controller MGCP: Media Gateway Control Protocol NTFY: Notify message (MGCP standard message) RSIP: Restart In Progress (MGCP standard message) RSVP: Resource Reservation Setup Protocol SGCP: Simple Gateway Control Protocol SRCP: Simple Resource Coordination Protocol")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MgcRedundancyObjects_ObjectIdentity = ObjectIdentity
mgcRedundancyObjects = _MgcRedundancyObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1)
)
_MgcRedundancyGrpTable_Object = MibTable
mgcRedundancyGrpTable = _MgcRedundancyGrpTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1)
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpTable.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpTable.setDescription("Multiple Media Gateway Controllers can be grouped together as part of the same MGC redundancy group. This configuration supports the notion of redundant Media Gateway Controllers. This table keeps track of the MGCs in a redundancy group. It is used to create MGC redundancy groups. MGCs can also be removed from a group.")
_MgcRedundancyGrpEntry_Object = MibTableRow
mgcRedundancyGrpEntry = _MgcRedundancyGrpEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1, 1)
)
mgcRedundancyGrpEntry.setIndexNames(
    (0, "CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpNum"),
    (0, "CISCO-WAN-MG-MIB", "mgcNumber"),
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpEntry.setDescription("Each row in the table is identified by an mgcRedundancyGrpNum and mgcNumber. Before adding an entry into this table the MGC has to be added in mgcTable defined in CISCO-WAN-MG-MIB. A single mgcRedundancyGrp can have multiple MGCs.")


class _MgcRedundancyGrpNum_Type(Integer32):
    """Custom type mgcRedundancyGrpNum based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgcRedundancyGrpNum_Type.__name__ = "Integer32"
_MgcRedundancyGrpNum_Object = MibTableColumn
mgcRedundancyGrpNum = _MgcRedundancyGrpNum_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1, 1, 1),
    _MgcRedundancyGrpNum_Type()
)
mgcRedundancyGrpNum.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mgcRedundancyGrpNum.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpNum.setDescription("This is the MGC group number. A group can contain more than 1 MGC. So for a group containing more than 1 MGC, there will be more than 1 row of this table that will have a common group number.")


class _MgcRedundancyGrpPref_Type(Integer32):
    """Custom type mgcRedundancyGrpPref based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_MgcRedundancyGrpPref_Type.__name__ = "Integer32"
_MgcRedundancyGrpPref_Object = MibTableColumn
mgcRedundancyGrpPref = _MgcRedundancyGrpPref_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1, 1, 2),
    _MgcRedundancyGrpPref_Type()
)
mgcRedundancyGrpPref.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedundancyGrpPref.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpPref.setDescription("Allows to configure the preference on a MGCs. The GW use this object in the selection of an MGC when there are multiple MGCs in the same MGC redundancy group. This object can be modified at any time while the mgcRedundancyGrpRowStatus is 'active'. It has to be unique among various MGCs of a same MGC redundancy group. The lower the number the higher the preference, for example 1 will have higher preference than 2.")


class _MgcRedundancyGrpActState_Type(Integer32):
    """Custom type mgcRedundancyGrpActState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("mgcActive", 1),
          ("mgcInactive", 2))
    )


_MgcRedundancyGrpActState_Type.__name__ = "Integer32"
_MgcRedundancyGrpActState_Object = MibTableColumn
mgcRedundancyGrpActState = _MgcRedundancyGrpActState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1, 1, 3),
    _MgcRedundancyGrpActState_Type()
)
mgcRedundancyGrpActState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcRedundancyGrpActState.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpActState.setDescription("This object is used to denote the status of MGC within an MGC Redundancy group. 'mgcActive' - Indicates the MGC is active or controlling the GW. 'mgcInactive' - Indicates the MGC is in standby state.")
_MgcRedundancyGrpRowStatus_Type = RowStatus
_MgcRedundancyGrpRowStatus_Object = MibTableColumn
mgcRedundancyGrpRowStatus = _MgcRedundancyGrpRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 1, 1, 4),
    _MgcRedundancyGrpRowStatus_Type()
)
mgcRedundancyGrpRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedundancyGrpRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. When the row is successfully created, the RowStatus would be set to 'active' by the agent. An entry may be deleted by setting the RowStatus to 'destroy'. Other options such as `createAndWait', 'notInService', 'notReady' are not supported. mgcRedundancyGrpNum, mgcNumber and mgcRedundancyGrpPref are the mandatory parameters while creating an entry.")
_MgcRedundancyGrpParamTable_Object = MibTable
mgcRedundancyGrpParamTable = _MgcRedundancyGrpParamTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 2)
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpParamTable.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpParamTable.setDescription("This table contains the parameters of the MGC redundancy groups like the association state and priority of the group within the GW. An entry in this table is implicitly created when the first MGC is added for an MGC redundancy group. The objects are set to their default values. When the last MGC from an MGC redundancy group is removed, the corresponding entry from this table is implicitly removed.")
_MgcRedundancyGrpParamEntry_Object = MibTableRow
mgcRedundancyGrpParamEntry = _MgcRedundancyGrpParamEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 2, 1)
)
mgcRedundancyGrpParamEntry.setIndexNames(
    (0, "CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpNum"),
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpParamEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpParamEntry.setDescription("Represents an individual entry in the mgcRedundancyGrpParamTable.")


class _MgcRedundancyGrpStateChangeNtfy_Type(TruthValue):
    """Custom type mgcRedundancyGrpStateChangeNtfy based on TruthValue"""
    defaultValue = 1


_MgcRedundancyGrpStateChangeNtfy_Type.__name__ = "TruthValue"
_MgcRedundancyGrpStateChangeNtfy_Object = MibTableColumn
mgcRedundancyGrpStateChangeNtfy = _MgcRedundancyGrpStateChangeNtfy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 2, 1, 1),
    _MgcRedundancyGrpStateChangeNtfy_Type()
)
mgcRedundancyGrpStateChangeNtfy.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgcRedundancyGrpStateChangeNtfy.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpStateChangeNtfy.setDescription("This object 'true(1) will enable sending state change notifications to the MGC. 'false(2)' will disable sending state change notifications to MGC, for example, if MGCP/SGCP is the protocol used, then RSIPs are sent to the MGC if this object is set to 'true(1)'.")


class _MgcRedundancyGrpCommState_Type(Integer32):
    """Custom type mgcRedundancyGrpCommState based on Integer32"""
    defaultValue = 2

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("commOk", 1),
          ("commLoss", 2))
    )


_MgcRedundancyGrpCommState_Type.__name__ = "Integer32"
_MgcRedundancyGrpCommState_Object = MibTableColumn
mgcRedundancyGrpCommState = _MgcRedundancyGrpCommState_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 2, 1, 2),
    _MgcRedundancyGrpCommState_Type()
)
mgcRedundancyGrpCommState.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    mgcRedundancyGrpCommState.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpCommState.setDescription("Represents the state of the communication between the GW and the MGC (call agent) group. The possible values are: 'commOk': This indicates that the communication between the gateway and the media gateway controller is ok. 'commLoss': This indicates that the communication between the GW and the MGC is lost. This object is set to 'commLoss' if no response is receive from any MGC in this group to a GW initiated message. If the GW is able to successfully send a message to the MGC or if a message is received from the MGC, the value of this object is set to 'commOk' else it will remain in the 'commLoss' state.")


class _MgcRedundancyGrpPriority_Type(Integer32):
    """Custom type mgcRedundancyGrpPriority based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_MgcRedundancyGrpPriority_Type.__name__ = "Integer32"
_MgcRedundancyGrpPriority_Object = MibTableColumn
mgcRedundancyGrpPriority = _MgcRedundancyGrpPriority_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 2, 1, 3),
    _MgcRedundancyGrpPriority_Type()
)
mgcRedundancyGrpPriority.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    mgcRedundancyGrpPriority.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpPriority.setDescription("This field determines the priority amongst the MGC redundancy groups within the GW. A MGC group with a priority of 0 means that the MGC group is not interested in receiving GW initiated messages. A group with a priority value of 1 has the highest preference. A higher value indicates a lower preference. Multiple MGC redundancy groups can have the same priority.")
_MgcRedundancyGrpProtocolTable_Object = MibTable
mgcRedundancyGrpProtocolTable = _MgcRedundancyGrpProtocolTable_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3)
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolTable.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolTable.setDescription("This table contains information about which protocols are being used in a particular association between the gateway and the MGC redundancy groups. Because there may be a number of different protocols in use for a particular control association between the gateway and an MGC group, this information is kept in a separate table rather than being included in mgcRedundancyGrpTable. In effect, it constitutes a relationship between mgcRedundancyGrpTable and mgSupportedProtocolTable defined in CISCO-WAN-MG-MIB. This table restricts all MGCs within a MGC redundancy group to have the same set of protocols defined.")
_MgcRedundancyGrpProtocolEntry_Object = MibTableRow
mgcRedundancyGrpProtocolEntry = _MgcRedundancyGrpProtocolEntry_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1)
)
mgcRedundancyGrpProtocolEntry.setIndexNames(
    (0, "CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpNum"),
    (0, "CISCO-WAN-MG-MIB", "mgProtocolNumber"),
)
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolEntry.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolEntry.setDescription("Represents an individual table entry in mgcRedundancyGrpProtocolTable. When active, it is expected that mgcRedundancyGrpNum and mgProtocolNumber contain valid values that maintain referential integrity into mgcRedundancyGrpTable and mgSupportedProtocolTable respectively. The attempt to create a row that would violate referential integrity shall be rejected.")
_MgcRedundancyGrpProtocolRowStatus_Type = RowStatus
_MgcRedundancyGrpProtocolRowStatus_Object = MibTableColumn
mgcRedundancyGrpProtocolRowStatus = _MgcRedundancyGrpProtocolRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 1),
    _MgcRedundancyGrpProtocolRowStatus_Type()
)
mgcRedundancyGrpProtocolRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGrpProtocolRowStatus.setDescription("Controls the creation and deletion of a table entry. An entry may be created using the 'createAndGo' option. When the row is successfully created, the mgcRedundancyGrpProtocolRowStatus would be set to 'active' by the agent. An entry can be modified at any time while the mgcRedundancyGrpProtocolRowStatus is 'active'. An entry may be deleted by setting the mgcRedundancyGrpProtocolRowStatus to 'destroy'.")


class _MgcRedGrpProtPersistEvtPolicy_Type(Integer32):
    """Custom type mgcRedGrpProtPersistEvtPolicy based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("quarantinePersistEvts", 1),
          ("notQuarantinePersistEvts", 2))
    )


_MgcRedGrpProtPersistEvtPolicy_Type.__name__ = "Integer32"
_MgcRedGrpProtPersistEvtPolicy_Object = MibTableColumn
mgcRedGrpProtPersistEvtPolicy = _MgcRedGrpProtPersistEvtPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 2),
    _MgcRedGrpProtPersistEvtPolicy_Type()
)
mgcRedGrpProtPersistEvtPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtPersistEvtPolicy.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtPersistEvtPolicy.setDescription("This object determines how the persistent events will be notified. Persistent events are events that call agent wants to be notified without explicitly requesting for it. A set of events can be provisioned on the Gateway as persistent events. Every event will have an action associated with it, which will determine, whether to be notified, ignored, accumulated etc.. MGC will specify the action when requesting the GW to notify the event. For persistent events the Action will be Notify. Call agent can change this by explicitly requesting the event associating an action with it. During the period where the Gateway has received a notification acknowledgement, and waiting for the next Request Notification, events could be observed. The Quarantine procedure determines what should be done with these events. This object is used to supercede the quarantine procedure, by enforcing loop, process as the quarantine procedure only for persistent events. During the period the Gateway has sent a Notification, and waiting for the acknowledgement all events including the persistent events will 'quarantinePersistEvts' - Quarantine Persistent events as in the case of non persistent events as determined by quarantine method. 'notQuarantinePersistEvts' - Don't quarantine Persistent events, and notify them. During the period the Gateway has sent a Notify and waiting for the acknowledgement, every event including persistent event will be quarantined. This value does not supercede that behaviour. This applies only during the period, where a Notify is acknowledged and waiting for the next RQNT where the quarantine method is 'step,process' or 'step,discard'. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtQuarantinePolicy_Type(Integer32):
    """Custom type mgcRedGrpProtQuarantinePolicy based on Integer32"""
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
        *(("stepProcess", 1),
          ("stepDiscard", 2),
          ("loopProcess", 3),
          ("loopDiscard", 4))
    )


_MgcRedGrpProtQuarantinePolicy_Type.__name__ = "Integer32"
_MgcRedGrpProtQuarantinePolicy_Object = MibTableColumn
mgcRedGrpProtQuarantinePolicy = _MgcRedGrpProtQuarantinePolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 3),
    _MgcRedGrpProtQuarantinePolicy_Type()
)
mgcRedGrpProtQuarantinePolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtQuarantinePolicy.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtQuarantinePolicy.setReference("Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Sections 3.2.2.18, 3.3.1, 3.3.2.")
if mibBuilder.loadTexts:
    mgcRedGrpProtQuarantinePolicy.setDescription("This object determines the quarantine policy when MGC doesn't explicitly specify one. When a Request Notification is received from the MGC, the Gateway on observing the first event that qualifies to be notified will generate a Notify message with the list of observed events including the event which triggered the Notify. After the MGC acknowledges the Notify, if further events are observed and an event which qualifies to be notified, the Gateway may notify the event, or quarantine it until the next Request Notification, based on the quarantine policy set by the MGC. When the MGC doesn't explicitly specify the quarantine policy, the protocol defines the default behaviour. The default behaviour varies with different versions of the protocol. This object allows the user to configure the default quarantine policy per protocol per redundancy group. The default value for this object will be set based on the protocol. 'stepProcess' - Process the events in the quarantine list, and after one Notify quarantine events until next Request Notification 'stepDiscard' - Discard the events in the quarantine list, and after one Notify quarantine events until next Request Notification 'loopProcess' - Process the events in the quarantine list, and notify observed events as and when need arises 'loopDiscard' - Discard the events in the quarantine list, and notify observed events as and when need arises The default value for MGCP 1.0 will be stepProcess and stepDiscard for the rest. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtSigEvtOnOffPolicy_Type(Integer32):
    """Custom type mgcRedGrpProtSigEvtOnOffPolicy based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("deleteEventNotPresent", 1),
          ("deleteOnlyNegatedEvent", 2))
    )


_MgcRedGrpProtSigEvtOnOffPolicy_Type.__name__ = "Integer32"
_MgcRedGrpProtSigEvtOnOffPolicy_Object = MibTableColumn
mgcRedGrpProtSigEvtOnOffPolicy = _MgcRedGrpProtSigEvtOnOffPolicy_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 4),
    _MgcRedGrpProtSigEvtOnOffPolicy_Type()
)
mgcRedGrpProtSigEvtOnOffPolicy.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtSigEvtOnOffPolicy.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtSigEvtOnOffPolicy.setDescription("This object enables the user to provision the way signaled events from CA are handled by the gateway. This is configurable on a per MGC redundancy group, per protocol basis. If the protocol is MGCP 1.0 the default of this object is 'deleteOnlyNegatedEvent', else it is set to 'deleteEventNotPresent'. If this object is set to 'deleteOnlyNegatedEvent', then the signal currently active on a endpoint/connection can be turned OFF only by parameterizing it with a (-) for eg: S: T/co1(-) will turn off co1 event on an endpoint. And can be turned ON by just providing the signal name or by parameterizing the signal name with a (+) for eg: S:T/co1(+), L/hd will turn on co1 and hd events on the endpoint. If this object is set to 'deleteEventNotPresent', then the signal/s can be turned OFF by providing empty S: list. The signal can be turned ON by simply providing the signal name. for eg: S: will turn OFF all active signals on the endpoint S: T/co1 will turn ON co1 signal. The configuration of this object only applies to on/off signals and not for brief or timeout signals. MGCP 0.1 specification says if an empty signaled list is provided it is meant to turn off all the currently turned on signaled events. However in MGCP 1.0 specification, it says that unless specifically requested by the CA to turn off (signal is parameterized by a (-)) the signal cannot be turned off, in other words an empty signal list does imply that the currently active signals should be turned off. Although the behavior of the gateway is specified in the specs, some MGC may not follow the MGCP 1.0 spec. Hence this MIB serves as an interop knob. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtProvisionalResponse_Type(Integer32):
    """Custom type mgcRedGrpProtProvisionalResponse based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sendProvisionalResponse", 1),
          ("notSendProvisionalResponse", 2))
    )


_MgcRedGrpProtProvisionalResponse_Type.__name__ = "Integer32"
_MgcRedGrpProtProvisionalResponse_Object = MibTableColumn
mgcRedGrpProtProvisionalResponse = _MgcRedGrpProtProvisionalResponse_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 5),
    _MgcRedGrpProtProvisionalResponse_Type()
)
mgcRedGrpProtProvisionalResponse.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtProvisionalResponse.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtProvisionalResponse.setDescription("This object enables or disables sending provisional response to the CA when processing a request received from the CA. The provisional response to the CA indicates that the GW is processing the request and will send a final response once the processing is complete. For example, if a CRCX request from the CA using MGCP protocol, requires that resources be reserved along the bearer path using RSVP, GW would send a provisional response if this parameter was set to true. It would then wait for the RSVP procedure to complete before sending the final response. On the other hand, if the value of this parameter was set to false, the final response will be sent out without waiting for the RSVP procedure to complete. When the RSVP procedure does complete, a NTFY will be sent from the GW indicating if the RSVP procedure was successful or not. The GW will receive provisional responses from the CA. These messages will be parsed and ignored regardless of this object. If the protocol supported by the CA is MGCP1.0, the default value for this object is 'sendProvisionalResponse'. In all other cases, it is 'notSendProvisionalResponse'. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtResponseAckAttr_Type(Integer32):
    """Custom type mgcRedGrpProtResponseAckAttr based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sendResponseAckAttr", 1),
          ("notSendResponseAckAttr", 2))
    )


_MgcRedGrpProtResponseAckAttr_Type.__name__ = "Integer32"
_MgcRedGrpProtResponseAckAttr_Object = MibTableColumn
mgcRedGrpProtResponseAckAttr = _MgcRedGrpProtResponseAckAttr_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 6),
    _MgcRedGrpProtResponseAckAttr_Type()
)
mgcRedGrpProtResponseAckAttr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtResponseAckAttr.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtResponseAckAttr.setReference("Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Sections 3.2.2.18, 3.3.1, 3.3.2.")
if mibBuilder.loadTexts:
    mgcRedGrpProtResponseAckAttr.setDescription("Every command from the MGC could contain Response Acknowledgement attribute. This attribute consists a list of transaction IDs which are acknowledged by the Call agent. The gateway on receiving this can free up the resources attached to this transaction ID. When this attribute is present in the Gateway response, it should contain an empty list of transaction ID. This attribute in the response from the Gateway is to invite a response acknowledgement message from the MGC for this response. This will be present in the final response sent by the gateway only when a provisional response had been sent prior to this final response for the same transaction. This object determines whether the Gateway should include response acknowledgement in the final response. This object does not determine the capability of the Gateway to receive response acknowledgement attribute as part of MGC commands. 'sendResponseAckAttr' - Gateway will include response acknowledgement attribute as part of final response when a provisional response had been sent earlier. 'notSendResponseAckAttr' - Gateway will not include response acknowledgement attribute as part of final response when a provisional response had been sent earlier. The default value will be 'sendResponseAckAttr' for MGCP 1.0 protocol and 'notSendResponseAckAttr' for every other protocol. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtDisconnectProcedure_Type(Integer32):
    """Custom type mgcRedGrpProtDisconnectProcedure based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("doDisconnectProcedure", 1),
          ("notDoDisconnectProcedure", 2))
    )


_MgcRedGrpProtDisconnectProcedure_Type.__name__ = "Integer32"
_MgcRedGrpProtDisconnectProcedure_Object = MibTableColumn
mgcRedGrpProtDisconnectProcedure = _MgcRedGrpProtDisconnectProcedure_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 7),
    _MgcRedGrpProtDisconnectProcedure_Type()
)
mgcRedGrpProtDisconnectProcedure.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtDisconnectProcedure.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtDisconnectProcedure.setReference("Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Section 4.4.7.")
if mibBuilder.loadTexts:
    mgcRedGrpProtDisconnectProcedure.setDescription("This attribute describes whether disconnected procedure is enabled/disabled per protocol per MGC group configured. The endpoint becomes disconnected when a gateway initiated commands are sent to the MGC and has not received any response from the MGC. The disconnected endpoint initiates the disconnected procedure by sending Restart in Progress command with restart method RM:disconnected to the MGC. When the object is set to 'doDisconnectProcedure', then the endpoint will start the disconnected procedure and sends 'Restart In Progress' command with the restart method RM:disconnected to the MGC. By default, the object is set to 'doDisconnectProcedure' for MGCP 1.0 and 'notDoDisconnectProcedure' for all other protocols. This object has no relevance when the protocol is SRCP.")


class _MgcRedGrpProtCancelGraceful_Type(Integer32):
    """Custom type mgcRedGrpProtCancelGraceful based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("sendCancelGraceful", 1),
          ("notSendCancelGraceful", 2))
    )


_MgcRedGrpProtCancelGraceful_Type.__name__ = "Integer32"
_MgcRedGrpProtCancelGraceful_Object = MibTableColumn
mgcRedGrpProtCancelGraceful = _MgcRedGrpProtCancelGraceful_Object(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 1, 3, 1, 8),
    _MgcRedGrpProtCancelGraceful_Type()
)
mgcRedGrpProtCancelGraceful.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mgcRedGrpProtCancelGraceful.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedGrpProtCancelGraceful.setReference("Media Gateway Control Protocol (MGCP), version 1.0 bis, May 10, 2001 : Section 4.4.7.")
if mibBuilder.loadTexts:
    mgcRedGrpProtCancelGraceful.setDescription("This attribute describes whether notification of RSIP cancel graceful is enabled/disabled per protocol per MGC group configured. The Restart in Progress command with the restart method of cancel graceful indicates that the gateway is canceling a previously issued 'graceful' restart in progress command. The endpoints are still in service. When the object is set to 'sendCancelGraceful', the gateway will send the Restart in Progress command with the restart method of cancel graceful indicating that it is canceling the previously sent 'graceful' Restart in Progress command. By default, the object is set to 'sendCancelGraceful' for MGCP 1.0 and 'notSendCancelGraceful' for all other protocols. This object has no relevance when the protocol is SRCP.")
_MgcRedunNotificationPrefix_ObjectIdentity = ObjectIdentity
mgcRedunNotificationPrefix = _MgcRedunNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 2)
)
_MgcRedunNotifications_ObjectIdentity = ObjectIdentity
mgcRedunNotifications = _MgcRedunNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 2, 0)
)
_MgcRedunMIBConformance_ObjectIdentity = ObjectIdentity
mgcRedunMIBConformance = _MgcRedunMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3)
)
_MgcRedunMIBCompliances_ObjectIdentity = ObjectIdentity
mgcRedunMIBCompliances = _MgcRedunMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 1)
)
_MgcRedunMIBGroups_ObjectIdentity = ObjectIdentity
mgcRedunMIBGroups = _MgcRedunMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 2)
)

# Managed Objects groups

mgcRedundancyGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 2, 1)
)
mgcRedundancyGroup.setObjects(
      *(("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpPref"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpActState"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpRowStatus"))
)
if mibBuilder.loadTexts:
    mgcRedundancyGroup.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyGroup.setDescription("This group contains objects that apply to the redundant media gateway controller group.")

mgcRedundancyParamGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 2, 2)
)
mgcRedundancyParamGroup.setObjects(
      *(("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpStateChangeNtfy"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpCommState"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpPriority"))
)
if mibBuilder.loadTexts:
    mgcRedundancyParamGroup.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyParamGroup.setDescription("This group contains objects that describe the parameters of an MGC redundancy group.")

mgcRedundancyProtocolGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 2, 3)
)
mgcRedundancyProtocolGroup.setObjects(
      *(("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGrpProtocolRowStatus"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtPersistEvtPolicy"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtQuarantinePolicy"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtSigEvtOnOffPolicy"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtProvisionalResponse"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtResponseAckAttr"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtDisconnectProcedure"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedGrpProtCancelGraceful"))
)
if mibBuilder.loadTexts:
    mgcRedundancyProtocolGroup.setStatus("current")
if mibBuilder.loadTexts:
    mgcRedundancyProtocolGroup.setDescription("This group contains the protocols configured for an MGC redundancy group.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

mgcRedunMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 351, 150, 22, 3, 1, 1)
)
mgcRedunMIBCompliance.setObjects(
      *(("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyGroup"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyParamGroup"),
        ("CISCO-WAN-MGC-REDUN-MIB", "mgcRedundancyProtocolGroup"))
)
if mibBuilder.loadTexts:
    mgcRedunMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mgcRedunMIBCompliance.setDescription("The compliance statement for the SNMP entities which implement MGC-REDUN-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-WAN-MGC-REDUN-MIB",
    **{"ciscoWanMgcRedunMIB": ciscoWanMgcRedunMIB,
       "mgcRedundancyObjects": mgcRedundancyObjects,
       "mgcRedundancyGrpTable": mgcRedundancyGrpTable,
       "mgcRedundancyGrpEntry": mgcRedundancyGrpEntry,
       "mgcRedundancyGrpNum": mgcRedundancyGrpNum,
       "mgcRedundancyGrpPref": mgcRedundancyGrpPref,
       "mgcRedundancyGrpActState": mgcRedundancyGrpActState,
       "mgcRedundancyGrpRowStatus": mgcRedundancyGrpRowStatus,
       "mgcRedundancyGrpParamTable": mgcRedundancyGrpParamTable,
       "mgcRedundancyGrpParamEntry": mgcRedundancyGrpParamEntry,
       "mgcRedundancyGrpStateChangeNtfy": mgcRedundancyGrpStateChangeNtfy,
       "mgcRedundancyGrpCommState": mgcRedundancyGrpCommState,
       "mgcRedundancyGrpPriority": mgcRedundancyGrpPriority,
       "mgcRedundancyGrpProtocolTable": mgcRedundancyGrpProtocolTable,
       "mgcRedundancyGrpProtocolEntry": mgcRedundancyGrpProtocolEntry,
       "mgcRedundancyGrpProtocolRowStatus": mgcRedundancyGrpProtocolRowStatus,
       "mgcRedGrpProtPersistEvtPolicy": mgcRedGrpProtPersistEvtPolicy,
       "mgcRedGrpProtQuarantinePolicy": mgcRedGrpProtQuarantinePolicy,
       "mgcRedGrpProtSigEvtOnOffPolicy": mgcRedGrpProtSigEvtOnOffPolicy,
       "mgcRedGrpProtProvisionalResponse": mgcRedGrpProtProvisionalResponse,
       "mgcRedGrpProtResponseAckAttr": mgcRedGrpProtResponseAckAttr,
       "mgcRedGrpProtDisconnectProcedure": mgcRedGrpProtDisconnectProcedure,
       "mgcRedGrpProtCancelGraceful": mgcRedGrpProtCancelGraceful,
       "mgcRedunNotificationPrefix": mgcRedunNotificationPrefix,
       "mgcRedunNotifications": mgcRedunNotifications,
       "mgcRedunMIBConformance": mgcRedunMIBConformance,
       "mgcRedunMIBCompliances": mgcRedunMIBCompliances,
       "mgcRedunMIBCompliance": mgcRedunMIBCompliance,
       "mgcRedunMIBGroups": mgcRedunMIBGroups,
       "mgcRedundancyGroup": mgcRedundancyGroup,
       "mgcRedundancyParamGroup": mgcRedundancyParamGroup,
       "mgcRedundancyProtocolGroup": mgcRedundancyProtocolGroup}
)
