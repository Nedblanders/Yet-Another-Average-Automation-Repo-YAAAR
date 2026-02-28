# SNMP MIB module (CISCO-PIM-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PIM-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:33:25 2026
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

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

(pimInterfaceStatus,
 pimRPSetHoldTime) = mibBuilder.importSymbols(
    "PIM-MIB",
    "pimInterfaceStatus",
    "pimRPSetHoldTime")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

ciscoPimMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184)
)
if mibBuilder.loadTexts:
    ciscoPimMIB.setRevisions(
        ("2000-11-02 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoPimMIB.setLastUpdated("200011020000Z")
if mibBuilder.loadTexts:
    ciscoPimMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPimMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS EMail: cs-ipmulticast@cisco.com ")
if mibBuilder.loadTexts:
    ciscoPimMIB.setDescription("This MIB module defines the cisco specific variables for Protocol Independent Multicast (PIM) management. These definitions are an extension of those defined in the IETF PIM MIB (RFC 2934).")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoPimMIBObjects_ObjectIdentity = ObjectIdentity
ciscoPimMIBObjects = _CiscoPimMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1)
)
_Cpim_ObjectIdentity = ObjectIdentity
cpim = _Cpim_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1)
)
_CpimInvalidRegisterMsgsRcvd_Type = Counter32
_CpimInvalidRegisterMsgsRcvd_Object = MibScalar
cpimInvalidRegisterMsgsRcvd = _CpimInvalidRegisterMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 1),
    _CpimInvalidRegisterMsgsRcvd_Type()
)
cpimInvalidRegisterMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimInvalidRegisterMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cpimInvalidRegisterMsgsRcvd.setDescription("A count of the number of invalid PIM Register messages received by this device. A PIM Register message is termed invalid if o the encapsulated IP header is malformed, o the destination of the PIM Register message is not the RP (Rendezvous Point) for the group in question, o the source/DR (Designated Router) address is not a valid unicast address.")
_CpimInvalidJoinPruneMsgsRcvd_Type = Counter32
_CpimInvalidJoinPruneMsgsRcvd_Object = MibScalar
cpimInvalidJoinPruneMsgsRcvd = _CpimInvalidJoinPruneMsgsRcvd_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 2),
    _CpimInvalidJoinPruneMsgsRcvd_Type()
)
cpimInvalidJoinPruneMsgsRcvd.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimInvalidJoinPruneMsgsRcvd.setStatus("current")
if mibBuilder.loadTexts:
    cpimInvalidJoinPruneMsgsRcvd.setDescription("A count of the number of invalid PIM Join/Prune messages received by this device. A PIM Join/Prune message is termed invalid if o the RP specified in the packet is not the RP for the group in question.")


class _CpimLastErrorType_Type(Integer32):
    """Custom type cpimLastErrorType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("none", 1),
          ("invalidRegister", 2),
          ("invalidJoinPrune", 3))
    )


_CpimLastErrorType_Type.__name__ = "Integer32"
_CpimLastErrorType_Object = MibScalar
cpimLastErrorType = _CpimLastErrorType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 3),
    _CpimLastErrorType_Type()
)
cpimLastErrorType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorType.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorType.setDescription("The type of the last invalid message that was received by this device.")
_CpimLastErrorOriginType_Type = InetAddressType
_CpimLastErrorOriginType_Object = MibScalar
cpimLastErrorOriginType = _CpimLastErrorOriginType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 4),
    _CpimLastErrorOriginType_Type()
)
cpimLastErrorOriginType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorOriginType.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorOriginType.setDescription("Represents the type of address stored in cpimLastErrorOrigin. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CpimLastErrorOrigin_Type = InetAddress
_CpimLastErrorOrigin_Object = MibScalar
cpimLastErrorOrigin = _CpimLastErrorOrigin_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 5),
    _CpimLastErrorOrigin_Type()
)
cpimLastErrorOrigin.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorOrigin.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorOrigin.setDescription("This object represents the Network Layer Address of the source that originated the last invalid packet. The type of address stored depends on the value in cpimLastErrorOriginType. The value of this object represents the Network Layer Address of the Designated Router (DR) whenever the value of cpimLastErrorGroup is a zero-length address, for eg. when encapsulated IP header is malformed. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CpimLastErrorGroupType_Type = InetAddressType
_CpimLastErrorGroupType_Object = MibScalar
cpimLastErrorGroupType = _CpimLastErrorGroupType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 6),
    _CpimLastErrorGroupType_Type()
)
cpimLastErrorGroupType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorGroupType.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorGroupType.setDescription("Represents the type of address stored in cpimLastErrorGroup. The value of this object is unknown(0) if there is a problem in the packet received from the DR. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CpimLastErrorGroup_Type = InetAddress
_CpimLastErrorGroup_Object = MibScalar
cpimLastErrorGroup = _CpimLastErrorGroup_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 7),
    _CpimLastErrorGroup_Type()
)
cpimLastErrorGroup.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorGroup.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorGroup.setDescription("The IP multicast group address to which the last invalid packet was addressed. The type of address stored depends on the value in cpimLastErrorGroupType. The value of this object is a zero-length InetAddress if there is a problem in the packet received from the DR, for eg. a malformed encapsulated IP header. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CpimLastErrorRPType_Type = InetAddressType
_CpimLastErrorRPType_Object = MibScalar
cpimLastErrorRPType = _CpimLastErrorRPType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 8),
    _CpimLastErrorRPType_Type()
)
cpimLastErrorRPType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorRPType.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorRPType.setDescription("Represents the type of address stored in cpimLastErrorRP. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CpimLastErrorRP_Type = InetAddress
_CpimLastErrorRP_Object = MibScalar
cpimLastErrorRP = _CpimLastErrorRP_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 1, 1, 9),
    _CpimLastErrorRP_Type()
)
cpimLastErrorRP.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimLastErrorRP.setStatus("current")
if mibBuilder.loadTexts:
    cpimLastErrorRP.setDescription("The address of the RP, as per the last invalid packet. The type of address stored depends on the value in cpimLastErrorRPType. The value of this object is irrelevant if the value of cpimLastErrorType is none(1).")
_CiscoPimMIBNotificationPrefix_ObjectIdentity = ObjectIdentity
ciscoPimMIBNotificationPrefix = _CiscoPimMIBNotificationPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2)
)
_CiscoPimMIBNotifications_ObjectIdentity = ObjectIdentity
ciscoPimMIBNotifications = _CiscoPimMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0)
)
_CiscoPimMIBNotificationObjects_ObjectIdentity = ObjectIdentity
ciscoPimMIBNotificationObjects = _CiscoPimMIBNotificationObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 1)
)


class _CpimRPMappingChangeType_Type(Integer32):
    """Custom type cpimRPMappingChangeType based on Integer32"""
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
        *(("newMapping", 1),
          ("deletedMapping", 2),
          ("modifiedOldMapping", 3),
          ("modifiedNewMapping", 4))
    )


_CpimRPMappingChangeType_Type.__name__ = "Integer32"
_CpimRPMappingChangeType_Object = MibScalar
cpimRPMappingChangeType = _CpimRPMappingChangeType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 1, 1),
    _CpimRPMappingChangeType_Type()
)
cpimRPMappingChangeType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cpimRPMappingChangeType.setStatus("current")
if mibBuilder.loadTexts:
    cpimRPMappingChangeType.setDescription("Describes the operation that resulted in generation of cpimRPMappingChange notification. o newMapping, as the name suggests indicates that a new mapping has been added into the pimRPSetTable, o deletedMapping indicates that a mapping has been deleted from the pimRPSetTable, and, o modifiedXXXMapping indicates that an RP mapping (which already existed in the table) has been modified. The two modifications types i.e. modifiedOldMapping and modifiedNewMapping, are defined to differentiate the notification generated before modification from that generated after modification.")
_CiscoPimMIBConformance_ObjectIdentity = ObjectIdentity
ciscoPimMIBConformance = _CiscoPimMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3)
)
_CiscoPimMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoPimMIBCompliances = _CiscoPimMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3, 1)
)
_CiscoPimMIBGroups_ObjectIdentity = ObjectIdentity
ciscoPimMIBGroups = _CiscoPimMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3, 2)
)

# Managed Objects groups

ciscoPimSparseMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3, 2, 1)
)
ciscoPimSparseMIBGroup.setObjects(
      *(("CISCO-PIM-MIB", "cpimInvalidRegisterMsgsRcvd"),
        ("CISCO-PIM-MIB", "cpimInvalidJoinPruneMsgsRcvd"),
        ("CISCO-PIM-MIB", "cpimLastErrorType"),
        ("CISCO-PIM-MIB", "cpimLastErrorOriginType"),
        ("CISCO-PIM-MIB", "cpimLastErrorOrigin"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroupType"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroup"),
        ("CISCO-PIM-MIB", "cpimLastErrorRPType"),
        ("CISCO-PIM-MIB", "cpimLastErrorRP"))
)
if mibBuilder.loadTexts:
    ciscoPimSparseMIBGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPimSparseMIBGroup.setDescription("A collection of objects to support management of PIM Sparse mode on Cisco devices.")

ciscoPimNotificationObjectGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3, 2, 2)
)
ciscoPimNotificationObjectGroup.setObjects(
    ("CISCO-PIM-MIB", "cpimRPMappingChangeType")
)
if mibBuilder.loadTexts:
    ciscoPimNotificationObjectGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoPimNotificationObjectGroup.setDescription("A collection of objects that are supported only for notification purpose.")


# Notification objects

ciscoPimInterfaceUp = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0, 1)
)
ciscoPimInterfaceUp.setObjects(
    ("PIM-MIB", "pimInterfaceStatus")
)
if mibBuilder.loadTexts:
    ciscoPimInterfaceUp.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimInterfaceUp.setDescription("A ciscoPimInterfaceUp notification signifies the restoration of a PIM interface. This notification should be generated whenever pimInterfaceStatus transitions into the 'active' state. pimInterfaceStatus identifies the interface which was involved in the generation of this notification.")

ciscoPimInterfaceDown = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0, 2)
)
ciscoPimInterfaceDown.setObjects(
    ("PIM-MIB", "pimInterfaceStatus")
)
if mibBuilder.loadTexts:
    ciscoPimInterfaceDown.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimInterfaceDown.setDescription("A ciscoPimInterfaceDown notification signifies the loss of a PIM interface. This notification should be generated whenever an entry is about to be deleted from the PimInterfaceTable. pimInterfaceStatus identifies the interface which was involved in the generation of this notification.")

ciscoPimRPMappingChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0, 3)
)
ciscoPimRPMappingChange.setObjects(
      *(("PIM-MIB", "pimRPSetHoldTime"),
        ("CISCO-PIM-MIB", "cpimRPMappingChangeType"))
)
if mibBuilder.loadTexts:
    ciscoPimRPMappingChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimRPMappingChange.setDescription("A ciscoPimRPMappingChange notification signifies a change in the RP Mapping on the device in question. A change in RP Mapping could be because of addition of new entries to the RP Mapping cache, deletion of existing entries, or a modification to an existing mapping. The type of change is indicated by cpimRPMappingChangeType. pimRPSetHoldTime is used to identify the row in the pimRPSetTable that is responsible for the generation of this notification. In case of modification to existing entries, a notification should be generated once before the modification (with cpimRPMappingChangeType set to modifiedOldMapping) and once after modification (with cpimRPMappingChangeType set to modifiedNewMapping). NOTE: A high frequency of RP Mapping change could result in a large number of ciscoPimRPMappingChange notifications being generated. Hence, in environments where the possibility of a high frequency of RP Mapping change exists, enable this notification with utmost care.")

ciscoPimInvalidRegister = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0, 4)
)
ciscoPimInvalidRegister.setObjects(
      *(("CISCO-PIM-MIB", "cpimLastErrorOriginType"),
        ("CISCO-PIM-MIB", "cpimLastErrorOrigin"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroupType"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroup"),
        ("CISCO-PIM-MIB", "cpimLastErrorRPType"),
        ("CISCO-PIM-MIB", "cpimLastErrorRP"),
        ("CISCO-PIM-MIB", "cpimInvalidRegisterMsgsRcvd"))
)
if mibBuilder.loadTexts:
    ciscoPimInvalidRegister.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimInvalidRegister.setDescription("A ciscoPimInvalidRegister notification signifies that an invalid Register message was received by this device. This notification is generated whenever the cpimInvalidRegisterMsgsRcvd counter is incremented. cpimLastErrorOrigin, cpimLastErrorGroup, and cpimLastErrorRP should signify the source address, group address and the RP address in the invalid register packet.")

ciscoPimInvalidJoinPrune = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 2, 0, 5)
)
ciscoPimInvalidJoinPrune.setObjects(
      *(("CISCO-PIM-MIB", "cpimLastErrorOriginType"),
        ("CISCO-PIM-MIB", "cpimLastErrorOrigin"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroupType"),
        ("CISCO-PIM-MIB", "cpimLastErrorGroup"),
        ("CISCO-PIM-MIB", "cpimLastErrorRPType"),
        ("CISCO-PIM-MIB", "cpimLastErrorRP"),
        ("CISCO-PIM-MIB", "cpimInvalidJoinPruneMsgsRcvd"))
)
if mibBuilder.loadTexts:
    ciscoPimInvalidJoinPrune.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimInvalidJoinPrune.setDescription("A ciscoPimInvalidJoinPrune notification signifies the receipt of an invalid join/prune message. This notification is generated whenever the cpimInvalidJoinPruneMsgsRcvd counter is incremented. cpimLastErrorOrigin, cpimLastErrorGroup, and cpimLastErrorRP should signify the source address, group address and the RP address in the invalid join/prune packet.")


# Notifications groups


# Agent capabilities


# Module compliance

ciscoPimSparseMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 184, 3, 1, 1)
)
ciscoPimSparseMIBCompliance.setObjects(
      *(("CISCO-PIM-MIB", "ciscoPimSparseMIBGroup"),
        ("CISCO-PIM-MIB", "ciscoPimNotificationObjectGroup"))
)
if mibBuilder.loadTexts:
    ciscoPimSparseMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPimSparseMIBCompliance.setDescription("The compliance statement for devices running PIM Sparse Mode and implementing the CISCO PIM MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PIM-MIB",
    **{"ciscoPimMIB": ciscoPimMIB,
       "ciscoPimMIBObjects": ciscoPimMIBObjects,
       "cpim": cpim,
       "cpimInvalidRegisterMsgsRcvd": cpimInvalidRegisterMsgsRcvd,
       "cpimInvalidJoinPruneMsgsRcvd": cpimInvalidJoinPruneMsgsRcvd,
       "cpimLastErrorType": cpimLastErrorType,
       "cpimLastErrorOriginType": cpimLastErrorOriginType,
       "cpimLastErrorOrigin": cpimLastErrorOrigin,
       "cpimLastErrorGroupType": cpimLastErrorGroupType,
       "cpimLastErrorGroup": cpimLastErrorGroup,
       "cpimLastErrorRPType": cpimLastErrorRPType,
       "cpimLastErrorRP": cpimLastErrorRP,
       "ciscoPimMIBNotificationPrefix": ciscoPimMIBNotificationPrefix,
       "ciscoPimMIBNotifications": ciscoPimMIBNotifications,
       "ciscoPimInterfaceUp": ciscoPimInterfaceUp,
       "ciscoPimInterfaceDown": ciscoPimInterfaceDown,
       "ciscoPimRPMappingChange": ciscoPimRPMappingChange,
       "ciscoPimInvalidRegister": ciscoPimInvalidRegister,
       "ciscoPimInvalidJoinPrune": ciscoPimInvalidJoinPrune,
       "ciscoPimMIBNotificationObjects": ciscoPimMIBNotificationObjects,
       "cpimRPMappingChangeType": cpimRPMappingChangeType,
       "ciscoPimMIBConformance": ciscoPimMIBConformance,
       "ciscoPimMIBCompliances": ciscoPimMIBCompliances,
       "ciscoPimSparseMIBCompliance": ciscoPimSparseMIBCompliance,
       "ciscoPimMIBGroups": ciscoPimMIBGroups,
       "ciscoPimSparseMIBGroup": ciscoPimSparseMIBGroup,
       "ciscoPimNotificationObjectGroup": ciscoPimNotificationObjectGroup}
)
