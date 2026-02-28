# SNMP MIB module (CISCO-ITP-SP2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-SP2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:58 2026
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

(CItpTcAclId,) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcAclId")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(SnmpAdminString,) = mibBuilder.importSymbols(
    "SNMP-FRAMEWORK-MIB",
    "SnmpAdminString")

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
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention")


# MODULE-IDENTITY

ciscoItpSp2MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248)
)
if mibBuilder.loadTexts:
    ciscoItpSp2MIB.setRevisions(
        ("2002-09-16 00:00",
         "2002-02-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoItpSp2MIB.setLastUpdated("200209160000Z")
if mibBuilder.loadTexts:
    ciscoItpSp2MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoItpSp2MIB.setContactInfo(" Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoItpSp2MIB.setDescription("The MIB for providing information specified in ITU Q752 Monitoring and Measurements for Signaling System No. 7(SS7) Network. This information can be used to manage messages transported over SS7 Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signaling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT Signaling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of Signaling System No. 7. The ITP Quality of Service (QoS) model allows the definition of 8 QoS classes, 0 through 7. QoS classes can be assigned only SCTP links. Only one QoS class can be assigned to an SCTP link. Class 0 will be designated as the default class. Packets that are not classified to a designated QoS class will get assigned to the default class. Each provisioned QoS class can be assigned an IP precedence value or a Differential Services Code Point (DSCP). The default class is initialized to IP precedence zero (0). The default class initial TOS setting can be changed through the command line interface. The Type of Service (TOS) byte in the IP header will be set to the IP precedence or DSCP that is assigned to class. Every packet forwarded over an SCTP link that was provisioned for a given QoS class will have the TOS byte set. ")


# Types definitions


# TEXTUAL-CONVENTIONS



class CisTcQosClass(TextualConvention, Unsigned32):
    status = "deprecated"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "The quality of service classification to be assigned to the IP packets used to transport the SS7 messages. Zero is a special value and is reserved to carry all traffic that does not specify a Qos or when exact match of the specified Qos is not available."


# MIB Managed Objects in the order of their OIDs

_CiscoItpSp2MIBNotifications_ObjectIdentity = ObjectIdentity
ciscoItpSp2MIBNotifications = _CiscoItpSp2MIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 0)
)
_CiscoItpSp2MIBObjects_ObjectIdentity = ObjectIdentity
ciscoItpSp2MIBObjects = _CiscoItpSp2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1)
)
_CisEvents_ObjectIdentity = ObjectIdentity
cisEvents = _CisEvents_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1)
)
_CisEventSummryLoggedEvents_Type = Counter32
_CisEventSummryLoggedEvents_Object = MibScalar
cisEventSummryLoggedEvents = _CisEventSummryLoggedEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 1),
    _CisEventSummryLoggedEvents_Type()
)
cisEventSummryLoggedEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisEventSummryLoggedEvents.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventSummryLoggedEvents.setDescription("The number of SS7 events logged by this Signaling Point.")
_CisEventSummryDroppedEvents_Type = Counter32
_CisEventSummryDroppedEvents_Object = MibScalar
cisEventSummryDroppedEvents = _CisEventSummryDroppedEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 2),
    _CisEventSummryDroppedEvents_Type()
)
cisEventSummryDroppedEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisEventSummryDroppedEvents.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventSummryDroppedEvents.setDescription("The number of SS7 events that could not be logged due to unavailable resources.")


class _CisEventHistoryMaxEntries_Type(Unsigned32):
    """Custom type cisEventHistoryMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CisEventHistoryMaxEntries_Type.__name__ = "Unsigned32"
_CisEventHistoryMaxEntries_Object = MibScalar
cisEventHistoryMaxEntries = _CisEventHistoryMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 3),
    _CisEventHistoryMaxEntries_Type()
)
cisEventHistoryMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cisEventHistoryMaxEntries.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryMaxEntries.setDescription("The upper limit on the number of events that the cisEventsTable can contain. A value of 0 will prevent any history from being retained. When this table is full, the oldest entry will be deleted and a new one will be created.")


class _CisEventHistoryTableEntAllowed_Type(Unsigned32):
    """Custom type cisEventHistoryTableEntAllowed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_CisEventHistoryTableEntAllowed_Type.__name__ = "Unsigned32"
_CisEventHistoryTableEntAllowed_Object = MibScalar
cisEventHistoryTableEntAllowed = _CisEventHistoryTableEntAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 4),
    _CisEventHistoryTableEntAllowed_Type()
)
cisEventHistoryTableEntAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisEventHistoryTableEntAllowed.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryTableEntAllowed.setDescription("This object specifies the maximum number of events allowed in the events history table for the managed system.")
_CisEventHistoryTable_Object = MibTable
cisEventHistoryTable = _CisEventHistoryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cisEventHistoryTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryTable.setDescription("A table of SS7 events generated by this device.")
_CisEventHistoryTableEntry_Object = MibTableRow
cisEventHistoryTableEntry = _CisEventHistoryTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 5, 1)
)
cisEventHistoryTableEntry.setIndexNames(
    (0, "CISCO-ITP-SP2-MIB", "cisEventHistoryIndex"),
)
if mibBuilder.loadTexts:
    cisEventHistoryTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryTableEntry.setDescription("An SS7 event that was previously generated by this device. Each entry is indexed by a event index. An entry is added to this table for each SS7 event generated on the managed system. The table contains the latest number of events defined by the cisEventHistoryMaxEntries object. Once the table is full, the oldest entry is removed and a new entry is created to accommodate the new event.")


class _CisEventHistoryIndex_Type(Unsigned32):
    """Custom type cisEventHistoryIndex based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )


_CisEventHistoryIndex_Type.__name__ = "Unsigned32"
_CisEventHistoryIndex_Object = MibTableColumn
cisEventHistoryIndex = _CisEventHistoryIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 5, 1, 1),
    _CisEventHistoryIndex_Type()
)
cisEventHistoryIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisEventHistoryIndex.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryIndex.setDescription("A monotonically increasing integer for the sole purpose of indexing events. When it reaches the maximum value the agent flushes the event table and wraps the value back to 1.")


class _CisEventHistoryDescr_Type(SnmpAdminString):
    """Custom type cisEventHistoryDescr based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_CisEventHistoryDescr_Type.__name__ = "SnmpAdminString"
_CisEventHistoryDescr_Object = MibTableColumn
cisEventHistoryDescr = _CisEventHistoryDescr_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 1, 5, 1, 2),
    _CisEventHistoryDescr_Type()
)
cisEventHistoryDescr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cisEventHistoryDescr.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisEventHistoryDescr.setDescription("A brief description of the SS7 event. Each event provides information of state transitions specific to the SS7 protocol.")
_CisQos_ObjectIdentity = ObjectIdentity
cisQos = _CisQos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2)
)
_CisQosTable_Object = MibTable
cisQosTable = _CisQosTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cisQosTable.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosTable.setDescription("A table of information related to the defining Quality of Service to transport SS7 packets using SCTP/IP. Entries are added to this table via cisQosRowStatus in accordance with the RowStatusconvention.")
_CisQosTableEntry_Object = MibTableRow
cisQosTableEntry = _CisQosTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1)
)
cisQosTableEntry.setIndexNames(
    (0, "CISCO-ITP-SP2-MIB", "cisQosClass"),
)
if mibBuilder.loadTexts:
    cisQosTableEntry.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosTableEntry.setDescription("Each entry define information relate to a Quality of Service class as needed to transport SS7 packets using SCTP/IP.")
_CisQosClass_Type = CisTcQosClass
_CisQosClass_Object = MibTableColumn
cisQosClass = _CisQosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 1),
    _CisQosClass_Type()
)
cisQosClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cisQosClass.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosClass.setDescription("The quality of service class that can be defined to transport SS7 Packets using SCTP/IP.")


class _CisQosType_Type(Integer32):
    """Custom type cisQosType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipPrecedence", 1),
          ("ipDscp", 2))
    )


_CisQosType_Type.__name__ = "Integer32"
_CisQosType_Object = MibTableColumn
cisQosType = _CisQosType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 2),
    _CisQosType_Type()
)
cisQosType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisQosType.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosType.setDescription("Enumerated list of QoS type that can be defined. A value ipPrecedence suggests that IP Type of Service (TOS) is based on cisQosPrecedenceValue. A value ipDscp suggests that IP Type of Service (TOS) is based on cisQosIpDscp.")


class _CisQosPrecedenceValue_Type(Integer32):
    """Custom type cisQosPrecedenceValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 7),
    )


_CisQosPrecedenceValue_Type.__name__ = "Integer32"
_CisQosPrecedenceValue_Object = MibTableColumn
cisQosPrecedenceValue = _CisQosPrecedenceValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 3),
    _CisQosPrecedenceValue_Type()
)
cisQosPrecedenceValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisQosPrecedenceValue.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosPrecedenceValue.setDescription("A value to assign to the IP TOS bits in the IP datagram that carries one or more SS7 packets. The IP Precedence value is specified if cisQosType is ipPrecedence, otherwise it is -1.")


class _CisQosIpDscp_Type(Integer32):
    """Custom type cisQosIpDscp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 63),
    )


_CisQosIpDscp_Type.__name__ = "Integer32"
_CisQosIpDscp_Object = MibTableColumn
cisQosIpDscp = _CisQosIpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 4),
    _CisQosIpDscp_Type()
)
cisQosIpDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisQosIpDscp.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosIpDscp.setReference("Differentiated Services is described and defined in the RFCs: 2474, 2475, 2597, and 2598.")
if mibBuilder.loadTexts:
    cisQosIpDscp.setDescription("DiffServ CodePoint (DSCP) value to assign to the IP TOS bits in the IP datagram that carries one or more SS7 packets. DSCP provides scalable mechanisms to classify packets into groups or classes that have similar QoS requirements and then gives these groups the required treatment at every hop in the network. The DSCP value is specified if cisQosType is ipDscp, otherwise it is -1.")


class _CisQosAclId_Type(CItpTcAclId):
    """Custom type cisQosAclId based on CItpTcAclId"""
    defaultValue = 0


_CisQosAclId_Type.__name__ = "CItpTcAclId"
_CisQosAclId_Object = MibTableColumn
cisQosAclId = _CisQosAclId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 5),
    _CisQosAclId_Type()
)
cisQosAclId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisQosAclId.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosAclId.setDescription("ITP Access lists can be used to use information specific to SS7 packets to assign an Qos class. A value of zero indicates that no access control list is present.")
_CisQosRowStatus_Type = RowStatus
_CisQosRowStatus_Object = MibTableColumn
cisQosRowStatus = _CisQosRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 1, 2, 1, 1, 6),
    _CisQosRowStatus_Type()
)
cisQosRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cisQosRowStatus.setStatus("deprecated")
if mibBuilder.loadTexts:
    cisQosRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cisQosTable following the RowStatus textual convention.")
_CiscoItpSp2MIBConformance_ObjectIdentity = ObjectIdentity
ciscoItpSp2MIBConformance = _CiscoItpSp2MIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2)
)
_CiscoItpSp2MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoItpSp2MIBCompliances = _CiscoItpSp2MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2, 1)
)
_CiscoItpSp2MIBGroups_ObjectIdentity = ObjectIdentity
ciscoItpSp2MIBGroups = _CiscoItpSp2MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2, 2)
)

# Managed Objects groups

ciscoItpSp2EventsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2, 2, 1)
)
ciscoItpSp2EventsGroup.setObjects(
      *(("CISCO-ITP-SP2-MIB", "cisEventSummryLoggedEvents"),
        ("CISCO-ITP-SP2-MIB", "cisEventSummryDroppedEvents"),
        ("CISCO-ITP-SP2-MIB", "cisEventHistoryMaxEntries"),
        ("CISCO-ITP-SP2-MIB", "cisEventHistoryTableEntAllowed"),
        ("CISCO-ITP-SP2-MIB", "cisEventHistoryDescr"))
)
if mibBuilder.loadTexts:
    ciscoItpSp2EventsGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpSp2EventsGroup.setDescription("SS7 Event objects.")

ciscoItpSp2QosGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2, 2, 2)
)
ciscoItpSp2QosGroup.setObjects(
      *(("CISCO-ITP-SP2-MIB", "cisQosType"),
        ("CISCO-ITP-SP2-MIB", "cisQosPrecedenceValue"),
        ("CISCO-ITP-SP2-MIB", "cisQosIpDscp"),
        ("CISCO-ITP-SP2-MIB", "cisQosAclId"),
        ("CISCO-ITP-SP2-MIB", "cisQosRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoItpSp2QosGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoItpSp2QosGroup.setDescription("SS7 Quality of Service objects.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoItpSp2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 248, 2, 1, 1)
)
ciscoItpSp2MIBCompliance.setObjects(
      *(("CISCO-ITP-SP2-MIB", "ciscoItpSp2EventsGroup"),
        ("CISCO-ITP-SP2-MIB", "ciscoItpSp2QosGroup"))
)
if mibBuilder.loadTexts:
    ciscoItpSp2MIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoItpSp2MIBCompliance.setDescription("The compliance statement for entities which implement the Cisco Signaling Point2 MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-SP2-MIB",
    **{"CisTcQosClass": CisTcQosClass,
       "ciscoItpSp2MIB": ciscoItpSp2MIB,
       "ciscoItpSp2MIBNotifications": ciscoItpSp2MIBNotifications,
       "ciscoItpSp2MIBObjects": ciscoItpSp2MIBObjects,
       "cisEvents": cisEvents,
       "cisEventSummryLoggedEvents": cisEventSummryLoggedEvents,
       "cisEventSummryDroppedEvents": cisEventSummryDroppedEvents,
       "cisEventHistoryMaxEntries": cisEventHistoryMaxEntries,
       "cisEventHistoryTableEntAllowed": cisEventHistoryTableEntAllowed,
       "cisEventHistoryTable": cisEventHistoryTable,
       "cisEventHistoryTableEntry": cisEventHistoryTableEntry,
       "cisEventHistoryIndex": cisEventHistoryIndex,
       "cisEventHistoryDescr": cisEventHistoryDescr,
       "cisQos": cisQos,
       "cisQosTable": cisQosTable,
       "cisQosTableEntry": cisQosTableEntry,
       "cisQosClass": cisQosClass,
       "cisQosType": cisQosType,
       "cisQosPrecedenceValue": cisQosPrecedenceValue,
       "cisQosIpDscp": cisQosIpDscp,
       "cisQosAclId": cisQosAclId,
       "cisQosRowStatus": cisQosRowStatus,
       "ciscoItpSp2MIBConformance": ciscoItpSp2MIBConformance,
       "ciscoItpSp2MIBCompliances": ciscoItpSp2MIBCompliances,
       "ciscoItpSp2MIBCompliance": ciscoItpSp2MIBCompliance,
       "ciscoItpSp2MIBGroups": ciscoItpSp2MIBGroups,
       "ciscoItpSp2EventsGroup": ciscoItpSp2EventsGroup,
       "ciscoItpSp2QosGroup": ciscoItpSp2QosGroup}
)
