# SNMP MIB module (CISCO-ITP-GSP2-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-ITP-GSP2-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:40:09 2026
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

(cgspInstNetwork,) = mibBuilder.importSymbols(
    "CISCO-ITP-GSP-MIB",
    "cgspInstNetwork")

(CItpTcAclId,
 CItpTcLinkSLC,
 CItpTcLinksetId,
 CItpTcNetworkName,
 CItpTcPointCode,
 CItpTcXuaName) = mibBuilder.importSymbols(
    "CISCO-ITP-TC-MIB",
    "CItpTcAclId",
    "CItpTcLinkSLC",
    "CItpTcLinksetId",
    "CItpTcNetworkName",
    "CItpTcPointCode",
    "CItpTcXuaName")

(ciscoMgmt,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoMgmt")

(InetAddress,
 InetAddressType,
 InetPortNumber) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType",
    "InetPortNumber")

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
 TextualConvention,
 TimeStamp) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeStamp")


# MODULE-IDENTITY

ciscoGsp2MIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332)
)
if mibBuilder.loadTexts:
    ciscoGsp2MIB.setRevisions(
        ("2008-07-09 00:00",
         "2007-12-18 00:00",
         "2004-05-26 00:00",
         "2003-08-07 00:00",
         "2003-03-03 00:00")
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIB.setLastUpdated("200807090000Z")
if mibBuilder.loadTexts:
    ciscoGsp2MIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGsp2MIB.setContactInfo("Cisco Systems, Inc Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-ss7@cisco.com")
if mibBuilder.loadTexts:
    ciscoGsp2MIB.setDescription("The MIB for providing information specified in ITU Q752 Monitoring and Measurements for signalling System No. 7(SS7) Network. This information can be used to manage messages transported over SS7 Network via Cisco IP Transfer Point. The Cisco IP Transfer Point (ITP) is a hardware and software solution that transports SS7 traffic using IP. Each ITP node provides function similar to SS7 signalling point. The relevant ITU documents describing this technology is the ITU Q series, including ITU Q.700: Introduction to CCITT signalling System No. 7 and ITU Q.701 Functional description of the message transfer part (MTP) of signalling System No. 7. The ITP Quality of Service (QoS) model allows the definition of 8 QoS classes, 0 through 7. QoS classes can be assigned only SCTP links. Only one QoS class can be assigned to an SCTP link. Class 0 will be designated as the default class. Packets that are not classified to a designated QoS class will get assigned to the default class. Each provisioned QoS class can be assigned an IP precedence value or a Differential Services Code Point (DSCP). The default class is initialized to IP precedence zero (0). The default class initial TOS setting can be changed through the command line interface. The Type of Service (TOS) byte in the IP header will be set to the IP precedence or DSCP that is assigned to class. Every packet forwarded over an SCTP link that was provisioned for a given QoS class will have the TOS byte set.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Cgsp2TcQosClass(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 7),
    )

    if mibBuilder.loadTexts:
        description = "The quality of service classification to be assigned to the IP packets used to transport the SS7 messages. Zero is a special value and is reserved to carry all traffic that does not specify a Qos or when exact match of the specified Qos is not available."


class Cgsp2EventIndex(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 2147483647),
    )

    if mibBuilder.loadTexts:
        description = "A monotonically increasing integer for the sole purpose of indexing events. When it reaches the maximum value the agent flushes the event table and wraps the value back to 1. Where lower values represent older entries and higher values represent newer entries."


class CItpTcContextId(TextualConvention, Unsigned32):
    status = "current"
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4294967295),
    )

    if mibBuilder.loadTexts:
        description = "Each context is assigned an unique identifier starting with one and are monotonically increased by one."


class CItpTcContextType(TextualConvention, Integer32):
    status = "current"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              6)
        )
    )
    namedValues = NamedValues(
        *(("unknown", 0),
          ("cs7link", 1),
          ("asp", 6))
    )

    if mibBuilder.loadTexts:
        description = "Indicate type or resources ...."


# MIB Managed Objects in the order of their OIDs

_CiscoGsp2MIBNotifs_ObjectIdentity = ObjectIdentity
ciscoGsp2MIBNotifs = _CiscoGsp2MIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 0)
)
_CiscoGsp2MIBObjects_ObjectIdentity = ObjectIdentity
ciscoGsp2MIBObjects = _CiscoGsp2MIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1)
)
_Cgsp2Events_ObjectIdentity = ObjectIdentity
cgsp2Events = _Cgsp2Events_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1)
)
_Cgsp2EventTable_Object = MibTable
cgsp2EventTable = _Cgsp2EventTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1)
)
if mibBuilder.loadTexts:
    cgsp2EventTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventTable.setDescription("A table used to provide information about all types of events on a signalling point.")
_Cgsp2EventTableEntry_Object = MibTableRow
cgsp2EventTableEntry = _Cgsp2EventTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1)
)
cgsp2EventTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventType"),
)
if mibBuilder.loadTexts:
    cgsp2EventTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventTableEntry.setDescription("A table of SS7 events generated and received by a specific signalling point.")


class _Cgsp2EventType_Type(Integer32):
    """Custom type cgsp2EventType based on Integer32"""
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
        *(("as", 1),
          ("asp", 2),
          ("mtp3", 3),
          ("pc", 4))
    )


_Cgsp2EventType_Type.__name__ = "Integer32"
_Cgsp2EventType_Object = MibTableColumn
cgsp2EventType = _Cgsp2EventType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1, 1),
    _Cgsp2EventType_Type()
)
cgsp2EventType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventType.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventType.setDescription("The type of event history as follows. 'as' - Application Service 'asp' - Application Service Process 'mtp3' - Message Transport Protocol Level 3 'pc' - Point-code")
_Cgsp2EventLoggedEvents_Type = Counter32
_Cgsp2EventLoggedEvents_Object = MibTableColumn
cgsp2EventLoggedEvents = _Cgsp2EventLoggedEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1, 2),
    _Cgsp2EventLoggedEvents_Type()
)
cgsp2EventLoggedEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventLoggedEvents.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventLoggedEvents.setDescription("The number of events that have been logged.")
_Cgsp2EventDroppedEvents_Type = Counter32
_Cgsp2EventDroppedEvents_Object = MibTableColumn
cgsp2EventDroppedEvents = _Cgsp2EventDroppedEvents_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1, 3),
    _Cgsp2EventDroppedEvents_Type()
)
cgsp2EventDroppedEvents.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventDroppedEvents.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventDroppedEvents.setDescription("The number of events that could not be logged due to unavailable resources.")


class _Cgsp2EventMaxEntries_Type(Unsigned32):
    """Custom type cgsp2EventMaxEntries based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cgsp2EventMaxEntries_Type.__name__ = "Unsigned32"
_Cgsp2EventMaxEntries_Object = MibTableColumn
cgsp2EventMaxEntries = _Cgsp2EventMaxEntries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1, 4),
    _Cgsp2EventMaxEntries_Type()
)
cgsp2EventMaxEntries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    cgsp2EventMaxEntries.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMaxEntries.setDescription("The upper limit on the number of events that the event history can contain. A value of 0 will prevent any event history from being retained. When this table is full, the oldest entry will be deleted as a new entry is added.")


class _Cgsp2EventMaxEntriesAllowed_Type(Unsigned32):
    """Custom type cgsp2EventMaxEntriesAllowed based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cgsp2EventMaxEntriesAllowed_Type.__name__ = "Unsigned32"
_Cgsp2EventMaxEntriesAllowed_Object = MibTableColumn
cgsp2EventMaxEntriesAllowed = _Cgsp2EventMaxEntriesAllowed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 1, 1, 5),
    _Cgsp2EventMaxEntriesAllowed_Type()
)
cgsp2EventMaxEntriesAllowed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventMaxEntriesAllowed.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMaxEntriesAllowed.setDescription("This object specifies the maximum number of events that can be specified for cgsp2EventMaxEntries object.")
_Cgsp2EventAsTable_Object = MibTable
cgsp2EventAsTable = _Cgsp2EventAsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cgsp2EventAsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsTable.setDescription("A table of Application Service events generated per signalling point.")
_Cgsp2EventAsTableEntry_Object = MibTableRow
cgsp2EventAsTableEntry = _Cgsp2EventAsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2, 1)
)
cgsp2EventAsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventAsName"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventAsIndex"),
)
if mibBuilder.loadTexts:
    cgsp2EventAsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsTableEntry.setDescription("An entry is added to this table for each application service event associated with a particular application service. The table contains the latest number of events defined by the cgsp2EventMaxEntries object. Once the table is full, the oldest entry is removed and a new entry is created to accommodate the new event.")
_Cgsp2EventAsName_Type = CItpTcXuaName
_Cgsp2EventAsName_Object = MibTableColumn
cgsp2EventAsName = _Cgsp2EventAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2, 1, 1),
    _Cgsp2EventAsName_Type()
)
cgsp2EventAsName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventAsName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsName.setDescription("The application server name. This name has only local significance.")
_Cgsp2EventAsIndex_Type = Cgsp2EventIndex
_Cgsp2EventAsIndex_Object = MibTableColumn
cgsp2EventAsIndex = _Cgsp2EventAsIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2, 1, 2),
    _Cgsp2EventAsIndex_Type()
)
cgsp2EventAsIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventAsIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsIndex.setDescription("Index into application service event history.")


class _Cgsp2EventAsText_Type(SnmpAdminString):
    """Custom type cgsp2EventAsText based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_Cgsp2EventAsText_Type.__name__ = "SnmpAdminString"
_Cgsp2EventAsText_Object = MibTableColumn
cgsp2EventAsText = _Cgsp2EventAsText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2, 1, 3),
    _Cgsp2EventAsText_Type()
)
cgsp2EventAsText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventAsText.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsText.setDescription("A brief description of the application service event in text format.")
_Cgsp2EventAsTimestamp_Type = TimeStamp
_Cgsp2EventAsTimestamp_Object = MibTableColumn
cgsp2EventAsTimestamp = _Cgsp2EventAsTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 2, 1, 4),
    _Cgsp2EventAsTimestamp_Type()
)
cgsp2EventAsTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventAsTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAsTimestamp.setDescription("The value of sysUpTime at the time of the application service event was processed.")
_Cgsp2EventAspTable_Object = MibTable
cgsp2EventAspTable = _Cgsp2EventAspTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3)
)
if mibBuilder.loadTexts:
    cgsp2EventAspTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspTable.setDescription("A table of application service process events generated per signalling point.")
_Cgsp2EventAspTableEntry_Object = MibTableRow
cgsp2EventAspTableEntry = _Cgsp2EventAspTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3, 1)
)
cgsp2EventAspTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventAspName"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventAspIndex"),
)
if mibBuilder.loadTexts:
    cgsp2EventAspTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspTableEntry.setDescription("An entry is added to this table for each application service process event associated with a particular application service process. The table contains the latest number of events defined by the cgsp2EventMaxEntries object. Once the table is full, the oldest entry is removed and a new entry is created to accommodate the new event.")
_Cgsp2EventAspName_Type = CItpTcXuaName
_Cgsp2EventAspName_Object = MibTableColumn
cgsp2EventAspName = _Cgsp2EventAspName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3, 1, 1),
    _Cgsp2EventAspName_Type()
)
cgsp2EventAspName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventAspName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspName.setDescription("The application server process name. This name has only local significance.")
_Cgsp2EventAspIndex_Type = Cgsp2EventIndex
_Cgsp2EventAspIndex_Object = MibTableColumn
cgsp2EventAspIndex = _Cgsp2EventAspIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3, 1, 2),
    _Cgsp2EventAspIndex_Type()
)
cgsp2EventAspIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventAspIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspIndex.setDescription("Index into application service process event history.")


class _Cgsp2EventAspText_Type(SnmpAdminString):
    """Custom type cgsp2EventAspText based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_Cgsp2EventAspText_Type.__name__ = "SnmpAdminString"
_Cgsp2EventAspText_Object = MibTableColumn
cgsp2EventAspText = _Cgsp2EventAspText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3, 1, 3),
    _Cgsp2EventAspText_Type()
)
cgsp2EventAspText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventAspText.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspText.setDescription("A brief description of the application service process event in text format.")
_Cgsp2EventAspTimestamp_Type = TimeStamp
_Cgsp2EventAspTimestamp_Object = MibTableColumn
cgsp2EventAspTimestamp = _Cgsp2EventAspTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 3, 1, 4),
    _Cgsp2EventAspTimestamp_Type()
)
cgsp2EventAspTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventAspTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventAspTimestamp.setDescription("The value of sysUpTime at the time of the application service process event was received.")
_Cgsp2EventMtp3Table_Object = MibTable
cgsp2EventMtp3Table = _Cgsp2EventMtp3Table_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 4)
)
if mibBuilder.loadTexts:
    cgsp2EventMtp3Table.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Table.setDescription("A table of MTP3 events generated per signalling point.")
_Cgsp2EventMtp3TableEntry_Object = MibTableRow
cgsp2EventMtp3TableEntry = _Cgsp2EventMtp3TableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 4, 1)
)
cgsp2EventMtp3TableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventMtp3Index"),
)
if mibBuilder.loadTexts:
    cgsp2EventMtp3TableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMtp3TableEntry.setDescription("An MTP3 event that was previously generated by this signalling point. An entry is added to this table for each SS7 event generated on the managed system. The table contains the latest number of events defined by the cgsp2EventMaxEntries object. Once the table is full, the oldest entry is removed and a new entry is created to accommodate the new event.")
_Cgsp2EventMtp3Index_Type = Cgsp2EventIndex
_Cgsp2EventMtp3Index_Object = MibTableColumn
cgsp2EventMtp3Index = _Cgsp2EventMtp3Index_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 4, 1, 1),
    _Cgsp2EventMtp3Index_Type()
)
cgsp2EventMtp3Index.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Index.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Index.setDescription("Index into MTP3 event history.")


class _Cgsp2EventMtp3Text_Type(SnmpAdminString):
    """Custom type cgsp2EventMtp3Text based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_Cgsp2EventMtp3Text_Type.__name__ = "SnmpAdminString"
_Cgsp2EventMtp3Text_Object = MibTableColumn
cgsp2EventMtp3Text = _Cgsp2EventMtp3Text_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 4, 1, 2),
    _Cgsp2EventMtp3Text_Type()
)
cgsp2EventMtp3Text.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Text.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Text.setDescription("A brief description of the SS7 event in text format. Each event provides information of state transitions specific to the MTP3 protocol.")
_Cgsp2EventMtp3Timestamp_Type = TimeStamp
_Cgsp2EventMtp3Timestamp_Object = MibTableColumn
cgsp2EventMtp3Timestamp = _Cgsp2EventMtp3Timestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 4, 1, 3),
    _Cgsp2EventMtp3Timestamp_Type()
)
cgsp2EventMtp3Timestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Timestamp.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventMtp3Timestamp.setDescription("The value of sysUpTime at the time of the event was received by MTP3 layer.")
_Cgsp2EventPcTable_Object = MibTable
cgsp2EventPcTable = _Cgsp2EventPcTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5)
)
if mibBuilder.loadTexts:
    cgsp2EventPcTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPcTable.setDescription("A table of point-code events generated per signalling point.")
_Cgsp2EventPcTableEntry_Object = MibTableRow
cgsp2EventPcTableEntry = _Cgsp2EventPcTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5, 1)
)
cgsp2EventPcTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventPc"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2EventPcIndex"),
)
if mibBuilder.loadTexts:
    cgsp2EventPcTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPcTableEntry.setDescription("An entry is added to this table for each point-code event. The table contains the latest number of events defined by the cgsp2EventMaxEntries object. Once the table is full, the oldest entry is removed and a new entry is created to accommodate the new event.")
_Cgsp2EventPc_Type = CItpTcPointCode
_Cgsp2EventPc_Object = MibTableColumn
cgsp2EventPc = _Cgsp2EventPc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5, 1, 1),
    _Cgsp2EventPc_Type()
)
cgsp2EventPc.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventPc.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPc.setDescription("The point code number.")
_Cgsp2EventPcIndex_Type = Cgsp2EventIndex
_Cgsp2EventPcIndex_Object = MibTableColumn
cgsp2EventPcIndex = _Cgsp2EventPcIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5, 1, 2),
    _Cgsp2EventPcIndex_Type()
)
cgsp2EventPcIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2EventPcIndex.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPcIndex.setDescription("Index into point-code event history.")


class _Cgsp2EventPcText_Type(SnmpAdminString):
    """Custom type cgsp2EventPcText based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_Cgsp2EventPcText_Type.__name__ = "SnmpAdminString"
_Cgsp2EventPcText_Object = MibTableColumn
cgsp2EventPcText = _Cgsp2EventPcText_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5, 1, 3),
    _Cgsp2EventPcText_Type()
)
cgsp2EventPcText.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventPcText.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPcText.setDescription("A brief description of the point-code event in text format.")
_Cgsp2EventPcTimestamp_Type = TimeStamp
_Cgsp2EventPcTimestamp_Object = MibTableColumn
cgsp2EventPcTimestamp = _Cgsp2EventPcTimestamp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 1, 5, 1, 4),
    _Cgsp2EventPcTimestamp_Type()
)
cgsp2EventPcTimestamp.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2EventPcTimestamp.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2EventPcTimestamp.setDescription("The value of sysUpTime at the time of the point-code event was received.")
_Cgsp2Qos_ObjectIdentity = ObjectIdentity
cgsp2Qos = _Cgsp2Qos_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2)
)
_Cgsp2QosTable_Object = MibTable
cgsp2QosTable = _Cgsp2QosTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1)
)
if mibBuilder.loadTexts:
    cgsp2QosTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosTable.setDescription("A table of information related to the defining Quality of Service to transport SS7 packets using SCTP/IP. Entries are added to this table via cgsp2QosRowStatus in accordance with the RowStatusconvention.")
_Cgsp2QosTableEntry_Object = MibTableRow
cgsp2QosTableEntry = _Cgsp2QosTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1)
)
cgsp2QosTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP-MIB", "cgspInstNetwork"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2QosClass"),
)
if mibBuilder.loadTexts:
    cgsp2QosTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosTableEntry.setDescription("Each entry define information relate to a Quality of Service class as needed to transport SS7 packets using SCTP/IP.")
_Cgsp2QosClass_Type = Cgsp2TcQosClass
_Cgsp2QosClass_Object = MibTableColumn
cgsp2QosClass = _Cgsp2QosClass_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 1),
    _Cgsp2QosClass_Type()
)
cgsp2QosClass.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2QosClass.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosClass.setDescription("The quality of service class that can be defined to transport SS7 Packets using SCTP/IP.")


class _Cgsp2QosType_Type(Integer32):
    """Custom type cgsp2QosType based on Integer32"""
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


_Cgsp2QosType_Type.__name__ = "Integer32"
_Cgsp2QosType_Object = MibTableColumn
cgsp2QosType = _Cgsp2QosType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 2),
    _Cgsp2QosType_Type()
)
cgsp2QosType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2QosType.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosType.setDescription("Enumerated list of QoS type that can be defined. A value ipPrecedence suggests that IP Type of Service (TOS) is based on cgsp2QosPrecedenceValue. A value ipDscp suggests that IP Type of Service (TOS) is based on cgsp2QosIpDscp.")


class _Cgsp2QosPrecedenceValue_Type(Integer32):
    """Custom type cgsp2QosPrecedenceValue based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 7),
    )


_Cgsp2QosPrecedenceValue_Type.__name__ = "Integer32"
_Cgsp2QosPrecedenceValue_Object = MibTableColumn
cgsp2QosPrecedenceValue = _Cgsp2QosPrecedenceValue_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 3),
    _Cgsp2QosPrecedenceValue_Type()
)
cgsp2QosPrecedenceValue.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2QosPrecedenceValue.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosPrecedenceValue.setDescription("A value to assign to the IP TOS bits in the IP datagram that carries one or more SS7 packets. The IP Precedence value is specified if cgsp2QosType is ipPrecedence, otherwise it is -1.")


class _Cgsp2QosIpDscp_Type(Integer32):
    """Custom type cgsp2QosIpDscp based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 63),
    )


_Cgsp2QosIpDscp_Type.__name__ = "Integer32"
_Cgsp2QosIpDscp_Object = MibTableColumn
cgsp2QosIpDscp = _Cgsp2QosIpDscp_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 4),
    _Cgsp2QosIpDscp_Type()
)
cgsp2QosIpDscp.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2QosIpDscp.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosIpDscp.setReference("Differentiated Services is described and defined in the RFCs: 2474, 2475, 2597, and 2598.")
if mibBuilder.loadTexts:
    cgsp2QosIpDscp.setDescription("DiffServ CodePoint (DSCP) value to assign to the IP TOS bits in the IP datagram that carries one or more SS7 packets. DSCP provides scalable mechanisms to classify packets into groups or classes that have similar QoS requirements and then gives these groups the required treatment at every hop in the network. The DSCP value is specified if cgsp2QosType is ipDscp, otherwise it is -1.")


class _Cgsp2QosAclId_Type(CItpTcAclId):
    """Custom type cgsp2QosAclId based on CItpTcAclId"""
    defaultValue = 0


_Cgsp2QosAclId_Type.__name__ = "CItpTcAclId"
_Cgsp2QosAclId_Object = MibTableColumn
cgsp2QosAclId = _Cgsp2QosAclId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 5),
    _Cgsp2QosAclId_Type()
)
cgsp2QosAclId.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2QosAclId.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosAclId.setDescription("ITP Access lists can be used to use information specific to SS7 packets to assign an Qos class. A value of zero indicates that no access control list is present.")
_Cgsp2QosRowStatus_Type = RowStatus
_Cgsp2QosRowStatus_Object = MibTableColumn
cgsp2QosRowStatus = _Cgsp2QosRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 2, 1, 1, 6),
    _Cgsp2QosRowStatus_Type()
)
cgsp2QosRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2QosRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2QosRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsp2QosTable following the RowStatus textual convention.")
_Cgsp2LocalPeer_ObjectIdentity = ObjectIdentity
cgsp2LocalPeer = _Cgsp2LocalPeer_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3)
)
_Cgsp2LocalPeerTable_Object = MibTable
cgsp2LocalPeerTable = _Cgsp2LocalPeerTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1)
)
if mibBuilder.loadTexts:
    cgsp2LocalPeerTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerTable.setDescription("A local-peer table used establish SCTP associations. The port will be used to receive and sent requests to establish associations. Entries are added to this table via cgsp2LocalPeerRowStatus in accordance with the RowStatus convention.")
_Cgsp2LocalPeerTableEntry_Object = MibTableRow
cgsp2LocalPeerTableEntry = _Cgsp2LocalPeerTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1, 1)
)
cgsp2LocalPeerTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2LocalPeerPort"),
)
if mibBuilder.loadTexts:
    cgsp2LocalPeerTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerTableEntry.setDescription("A list of attributes of the local-peer.")
_Cgsp2LocalPeerPort_Type = InetPortNumber
_Cgsp2LocalPeerPort_Object = MibTableColumn
cgsp2LocalPeerPort = _Cgsp2LocalPeerPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1, 1, 1),
    _Cgsp2LocalPeerPort_Type()
)
cgsp2LocalPeerPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2LocalPeerPort.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerPort.setDescription("The local SCTP port for this local-peer. The value zero is not allowed.")


class _Cgsp2LocalPeerSlotNumber_Type(Integer32):
    """Custom type cgsp2LocalPeerSlotNumber based on Integer32"""
    defaultValue = -1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(-1, 32767),
    )


_Cgsp2LocalPeerSlotNumber_Type.__name__ = "Integer32"
_Cgsp2LocalPeerSlotNumber_Object = MibTableColumn
cgsp2LocalPeerSlotNumber = _Cgsp2LocalPeerSlotNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1, 1, 2),
    _Cgsp2LocalPeerSlotNumber_Type()
)
cgsp2LocalPeerSlotNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2LocalPeerSlotNumber.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerSlotNumber.setDescription("This value is used to specify to which slot the local-peer will be offloaded. A value of negative one indicates the local-peer is not offloaded.")
_Cgsp2LocalPeerRowStatus_Type = RowStatus
_Cgsp2LocalPeerRowStatus_Object = MibTableColumn
cgsp2LocalPeerRowStatus = _Cgsp2LocalPeerRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1, 1, 3),
    _Cgsp2LocalPeerRowStatus_Type()
)
cgsp2LocalPeerRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2LocalPeerRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerRowStatus.setDescription("The object is used by a management station to create or delete a row entry in cgsp2LocalPeerTable following the RowStatus textual convention.")


class _Cgsp2LocalPeerProcessorNumber_Type(Integer32):
    """Custom type cgsp2LocalPeerProcessorNumber based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_Cgsp2LocalPeerProcessorNumber_Type.__name__ = "Integer32"
_Cgsp2LocalPeerProcessorNumber_Object = MibTableColumn
cgsp2LocalPeerProcessorNumber = _Cgsp2LocalPeerProcessorNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 1, 1, 4),
    _Cgsp2LocalPeerProcessorNumber_Type()
)
cgsp2LocalPeerProcessorNumber.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2LocalPeerProcessorNumber.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LocalPeerProcessorNumber.setDescription("This value is used to specify to which processor the local-peer will be offloaded on the line card indicated by cgsp2LocalPeerSlotNumber. For certain line cards like Flexwan, this value corresponds to bay number instead of processor number.")
_Cgsp2LpIpAddrTable_Object = MibTable
cgsp2LpIpAddrTable = _Cgsp2LpIpAddrTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2)
)
if mibBuilder.loadTexts:
    cgsp2LpIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddrTable.setDescription("A table of Local IP addresses group together to form the local-peer used to establish SCTP associations. For a given local-peer, there can be multiple local IP addresses which are used for the multi-homing feature of the SCTP associations. This table lists out the configured local IP addresses. Entries are added to this table via cgsp2LocalPeerRowStatus in accordance with the RowStatus convention.")
_Cgsp2LpIpAddrTableEntry_Object = MibTableRow
cgsp2LpIpAddrTableEntry = _Cgsp2LpIpAddrTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2, 1)
)
cgsp2LpIpAddrTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2LocalPeerPort"),
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2LpIpAddressNumber"),
)
if mibBuilder.loadTexts:
    cgsp2LpIpAddrTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddrTableEntry.setDescription("A list of attributes of the Local IP addresses for the local-peer.")


class _Cgsp2LpIpAddressNumber_Type(Unsigned32):
    """Custom type cgsp2LpIpAddressNumber based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_Cgsp2LpIpAddressNumber_Type.__name__ = "Unsigned32"
_Cgsp2LpIpAddressNumber_Object = MibTableColumn
cgsp2LpIpAddressNumber = _Cgsp2LpIpAddressNumber_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2, 1, 1),
    _Cgsp2LpIpAddressNumber_Type()
)
cgsp2LpIpAddressNumber.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressNumber.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressNumber.setDescription("This object specifies the index for the instance's IP address.")
_Cgsp2LpIpAddressType_Type = InetAddressType
_Cgsp2LpIpAddressType_Object = MibTableColumn
cgsp2LpIpAddressType = _Cgsp2LpIpAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2, 1, 2),
    _Cgsp2LpIpAddressType_Type()
)
cgsp2LpIpAddressType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressType.setDescription("This object contains the type of the local IP address used to create the association.")
_Cgsp2LpIpAddress_Type = InetAddress
_Cgsp2LpIpAddress_Object = MibTableColumn
cgsp2LpIpAddress = _Cgsp2LpIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2, 1, 3),
    _Cgsp2LpIpAddress_Type()
)
cgsp2LpIpAddress.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2LpIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddress.setDescription("This object contains the local IP address used to create association associations.")
_Cgsp2LpIpAddressRowStatus_Type = RowStatus
_Cgsp2LpIpAddressRowStatus_Object = MibTableColumn
cgsp2LpIpAddressRowStatus = _Cgsp2LpIpAddressRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 3, 2, 1, 4),
    _Cgsp2LpIpAddressRowStatus_Type()
)
cgsp2LpIpAddressRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2LpIpAddressRowStatus.setDescription("The object is used by a management station to create or delete the row entry in cgsp2LpIpAddrTable following the RowStatus textual convention.")
_Cgsp2Mtp3Errors_ObjectIdentity = ObjectIdentity
cgsp2Mtp3Errors = _Cgsp2Mtp3Errors_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4)
)
_Cgsp2Mtp3ErrorsTable_Object = MibTable
cgsp2Mtp3ErrorsTable = _Cgsp2Mtp3ErrorsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4, 1)
)
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsTable.setDescription("A table of MTP3 errors that have occurred on all Signalling Point supported by this device.")
_Cgsp2Mtp3ErrorsTableEntry_Object = MibTableRow
cgsp2Mtp3ErrorsTableEntry = _Cgsp2Mtp3ErrorsTableEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4, 1, 1)
)
cgsp2Mtp3ErrorsTableEntry.setIndexNames(
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2Mtp3ErrorsType"),
)
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsTableEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsTableEntry.setDescription("A list of attributes used to provide a summary of the various MTP3 errors encountered by the device.")


class _Cgsp2Mtp3ErrorsType_Type(Unsigned32):
    """Custom type cgsp2Mtp3ErrorsType based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 65535),
    )


_Cgsp2Mtp3ErrorsType_Type.__name__ = "Unsigned32"
_Cgsp2Mtp3ErrorsType_Object = MibTableColumn
cgsp2Mtp3ErrorsType = _Cgsp2Mtp3ErrorsType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4, 1, 1, 1),
    _Cgsp2Mtp3ErrorsType_Type()
)
cgsp2Mtp3ErrorsType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsType.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsType.setDescription("This object specifies the index for the various error types.")


class _Cgsp2Mtp3ErrorsDescription_Type(SnmpAdminString):
    """Custom type cgsp2Mtp3ErrorsDescription based on SnmpAdminString"""
    subtypeSpec = SnmpAdminString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 255),
    )


_Cgsp2Mtp3ErrorsDescription_Type.__name__ = "SnmpAdminString"
_Cgsp2Mtp3ErrorsDescription_Object = MibTableColumn
cgsp2Mtp3ErrorsDescription = _Cgsp2Mtp3ErrorsDescription_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4, 1, 1, 2),
    _Cgsp2Mtp3ErrorsDescription_Type()
)
cgsp2Mtp3ErrorsDescription.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsDescription.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsDescription.setDescription("A brief description of the MTP3 error in text format.")
_Cgsp2Mtp3ErrorsCount_Type = Counter64
_Cgsp2Mtp3ErrorsCount_Object = MibTableColumn
cgsp2Mtp3ErrorsCount = _Cgsp2Mtp3ErrorsCount_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 4, 1, 1, 3),
    _Cgsp2Mtp3ErrorsCount_Type()
)
cgsp2Mtp3ErrorsCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsCount.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2Mtp3ErrorsCount.setDescription("Number of errors encountered for this type of MTP3 error as described in cgsp2Mtp3ErrorsDescription object.")
_Cgsp2Operation_ObjectIdentity = ObjectIdentity
cgsp2Operation = _Cgsp2Operation_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 5)
)


class _Cgsp2OperMtp3Offload_Type(Integer32):
    """Custom type cgsp2OperMtp3Offload based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("main", 1),
          ("offload", 2))
    )


_Cgsp2OperMtp3Offload_Type.__name__ = "Integer32"
_Cgsp2OperMtp3Offload_Object = MibScalar
cgsp2OperMtp3Offload = _Cgsp2OperMtp3Offload_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 5, 1),
    _Cgsp2OperMtp3Offload_Type()
)
cgsp2OperMtp3Offload.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2OperMtp3Offload.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2OperMtp3Offload.setDescription("Indicates location of MTP3 management function as follows. 'main' - MTP3 Management function operates only on main processor. 'offload' - MTP3 Management function operates on main processor and other available processors.")


class _Cgsp2OperRedundancy_Type(Integer32):
    """Custom type cgsp2OperRedundancy based on Integer32"""
    defaultValue = 1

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
          ("local", 2),
          ("distributed", 3))
    )


_Cgsp2OperRedundancy_Type.__name__ = "Integer32"
_Cgsp2OperRedundancy_Object = MibScalar
cgsp2OperRedundancy = _Cgsp2OperRedundancy_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 5, 2),
    _Cgsp2OperRedundancy_Type()
)
cgsp2OperRedundancy.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2OperRedundancy.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2OperRedundancy.setDescription("The redundancy capability of devices for signalling points defined on this device as follows. 'none' - Device is not configured to support redundancy features. 'local' - Device provides redundancy by using backup processor on same device. 'distributed' - Device provides redundancy by using processors on two or more different physical device.")
_Cgsp2Context_ObjectIdentity = ObjectIdentity
cgsp2Context = _Cgsp2Context_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6)
)
_Cgsp2ContextTable_Object = MibTable
cgsp2ContextTable = _Cgsp2ContextTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1)
)
if mibBuilder.loadTexts:
    cgsp2ContextTable.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextTable.setDescription("DCS(Data Collector Server) use ContextId as index to get additional information about the resource being monitoring. This table provides informations used to identify the resource(link or ASP).")
_Cgsp2ContextEntry_Object = MibTableRow
cgsp2ContextEntry = _Cgsp2ContextEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1)
)
cgsp2ContextEntry.setIndexNames(
    (0, "CISCO-ITP-GSP2-MIB", "cgsp2ContextIdentifier"),
)
if mibBuilder.loadTexts:
    cgsp2ContextEntry.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextEntry.setDescription("Each entry (conceptual row) represents a resource(Link or ASP) that can be monitored by the the Probeless Monitor Feature. Each are added to deleted from this table as Link and ASP are configured.")
_Cgsp2ContextIdentifier_Type = CItpTcContextId
_Cgsp2ContextIdentifier_Object = MibTableColumn
cgsp2ContextIdentifier = _Cgsp2ContextIdentifier_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 1),
    _Cgsp2ContextIdentifier_Type()
)
cgsp2ContextIdentifier.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cgsp2ContextIdentifier.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextIdentifier.setDescription("The unique Id for LINK or ASP to Application")
_Cgsp2ContextType_Type = CItpTcContextType
_Cgsp2ContextType_Object = MibTableColumn
cgsp2ContextType = _Cgsp2ContextType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 2),
    _Cgsp2ContextType_Type()
)
cgsp2ContextType.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextType.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextType.setDescription("This object indicate the type of resource Link or ASP.")
_Cgsp2ContextLinksetName_Type = CItpTcLinksetId
_Cgsp2ContextLinksetName_Object = MibTableColumn
cgsp2ContextLinksetName = _Cgsp2ContextLinksetName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 3),
    _Cgsp2ContextLinksetName_Type()
)
cgsp2ContextLinksetName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextLinksetName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextLinksetName.setDescription("The name of the Linkset in which the link is configured and this object only applies when the cgsp2ContextType indicates the resource is a Link.")
_Cgsp2ContextSlc_Type = CItpTcLinkSLC
_Cgsp2ContextSlc_Object = MibTableColumn
cgsp2ContextSlc = _Cgsp2ContextSlc_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 4),
    _Cgsp2ContextSlc_Type()
)
cgsp2ContextSlc.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextSlc.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextSlc.setReference("ITU Q.704 Signalling network functions and messages. ANSI T1.111 Telecommunications - Signalling system No. 7 (SS7)-Message Transfer Part (MTP).")
if mibBuilder.loadTexts:
    cgsp2ContextSlc.setDescription("The Signalling Link Code for this link.This object only applies when the cgsp2ContextType indicates the resource is an Link.")
_Cgsp2ContextAsName_Type = CItpTcXuaName
_Cgsp2ContextAsName_Object = MibTableColumn
cgsp2ContextAsName = _Cgsp2ContextAsName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 5),
    _Cgsp2ContextAsName_Type()
)
cgsp2ContextAsName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextAsName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextAsName.setDescription("The Aplication server name.This object only applies when the cgsp2ContextType indicates the resource is an ASP.")
_Cgsp2ContextAspName_Type = CItpTcXuaName
_Cgsp2ContextAspName_Object = MibTableColumn
cgsp2ContextAspName = _Cgsp2ContextAspName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 6),
    _Cgsp2ContextAspName_Type()
)
cgsp2ContextAspName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextAspName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextAspName.setDescription("The Application Server Process Name.This object only applies when the cgsp2ContextType indicates the resource is an ASP.")
_Cgsp2ContextNetworkName_Type = CItpTcNetworkName
_Cgsp2ContextNetworkName_Object = MibTableColumn
cgsp2ContextNetworkName = _Cgsp2ContextNetworkName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 1, 6, 1, 1, 7),
    _Cgsp2ContextNetworkName_Type()
)
cgsp2ContextNetworkName.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgsp2ContextNetworkName.setStatus("current")
if mibBuilder.loadTexts:
    cgsp2ContextNetworkName.setDescription("The Network name configure for the instance in ITP")
_CiscoGsp2MIBConform_ObjectIdentity = ObjectIdentity
ciscoGsp2MIBConform = _CiscoGsp2MIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2)
)
_CiscoGsp2MIBCompliances_ObjectIdentity = ObjectIdentity
ciscoGsp2MIBCompliances = _CiscoGsp2MIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1)
)
_CiscoGsp2MIBGroups_ObjectIdentity = ObjectIdentity
ciscoGsp2MIBGroups = _CiscoGsp2MIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2)
)

# Managed Objects groups

ciscoGsp2EventsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 1)
)
ciscoGsp2EventsGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2EventLoggedEvents"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventDroppedEvents"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventMaxEntries"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventMaxEntriesAllowed"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventMtp3Text"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventMtp3Timestamp"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventAsText"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventAsTimestamp"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventAspText"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventAspTimestamp"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventPcText"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2EventPcTimestamp"))
)
if mibBuilder.loadTexts:
    ciscoGsp2EventsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2EventsGroup.setDescription("SS7 Event objects.")

ciscoGsp2QosGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 2)
)
ciscoGsp2QosGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2QosType"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2QosPrecedenceValue"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2QosIpDscp"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2QosAclId"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2QosRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsp2QosGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2QosGroup.setDescription("SS7 Quality of Service objects.")

ciscoGsp2LocalPeerGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 3)
)
ciscoGsp2LocalPeerGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2LocalPeerSlotNumber"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2LocalPeerRowStatus"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2LpIpAddressType"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2LpIpAddress"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2LpIpAddressRowStatus"))
)
if mibBuilder.loadTexts:
    ciscoGsp2LocalPeerGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2LocalPeerGroup.setDescription("SS7 Local Peer objects.")

ciscoGsp2Mtp3ErrorsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 4)
)
ciscoGsp2Mtp3ErrorsGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2Mtp3ErrorsDescription"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2Mtp3ErrorsCount"))
)
if mibBuilder.loadTexts:
    ciscoGsp2Mtp3ErrorsGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2Mtp3ErrorsGroup.setDescription("SS7 MTP3 Error objects.")

ciscoGsp2OperationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 5)
)
ciscoGsp2OperationGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2OperMtp3Offload"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2OperRedundancy"))
)
if mibBuilder.loadTexts:
    ciscoGsp2OperationGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2OperationGroup.setDescription("SS7 operation redundancy objects.")

ciscoGsp2LocalPeerGroupSup1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 6)
)
ciscoGsp2LocalPeerGroupSup1.setObjects(
    ("CISCO-ITP-GSP2-MIB", "cgsp2LocalPeerProcessorNumber")
)
if mibBuilder.loadTexts:
    ciscoGsp2LocalPeerGroupSup1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2LocalPeerGroupSup1.setDescription("SS7 Local Peer supplemental object to ciscoGsp2LocalPeerGroup.")

ciscoGsp2ContextGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 2, 7)
)
ciscoGsp2ContextGroup.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "cgsp2ContextType"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2ContextLinksetName"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2ContextSlc"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2ContextAsName"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2ContextAspName"),
        ("CISCO-ITP-GSP2-MIB", "cgsp2ContextNetworkName"))
)
if mibBuilder.loadTexts:
    ciscoGsp2ContextGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoGsp2ContextGroup.setDescription("ContextTable object to ciscoGsp2ContextGroup.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoGsp2MIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1, 1)
)
ciscoGsp2MIBCompliance.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "ciscoGsp2EventsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2QosGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsp2MIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIBCompliance.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSP2-MIB.my MIB")

ciscoGsp2MIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1, 2)
)
ciscoGsp2MIBComplianceRev1.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "ciscoGsp2EventsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2QosGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2Mtp3ErrorsGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev1.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev1.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSP2-MIB.my MIB")

ciscoGsp2MIBComplianceRev2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1, 3)
)
ciscoGsp2MIBComplianceRev2.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "ciscoGsp2EventsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2QosGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2Mtp3ErrorsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2OperationGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev2.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSP2-MIB.my MIB")

ciscoGsp2MIBComplianceRev3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1, 4)
)
ciscoGsp2MIBComplianceRev3.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "ciscoGsp2EventsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2QosGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2Mtp3ErrorsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2OperationGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroupSup1"))
)
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev3.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSP2-MIB.my MIB")

ciscoGsp2MIBComplianceRev4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 332, 2, 1, 5)
)
ciscoGsp2MIBComplianceRev4.setObjects(
      *(("CISCO-ITP-GSP2-MIB", "ciscoGsp2EventsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2QosGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2Mtp3ErrorsGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2OperationGroup"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2LocalPeerGroupSup1"),
        ("CISCO-ITP-GSP2-MIB", "ciscoGsp2ContextGroup"))
)
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev4.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoGsp2MIBComplianceRev4.setDescription("The compliance statement for entities which implement the CISCO-ITP-GSP2-MIB.my MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-ITP-GSP2-MIB",
    **{"Cgsp2TcQosClass": Cgsp2TcQosClass,
       "Cgsp2EventIndex": Cgsp2EventIndex,
       "CItpTcContextId": CItpTcContextId,
       "CItpTcContextType": CItpTcContextType,
       "ciscoGsp2MIB": ciscoGsp2MIB,
       "ciscoGsp2MIBNotifs": ciscoGsp2MIBNotifs,
       "ciscoGsp2MIBObjects": ciscoGsp2MIBObjects,
       "cgsp2Events": cgsp2Events,
       "cgsp2EventTable": cgsp2EventTable,
       "cgsp2EventTableEntry": cgsp2EventTableEntry,
       "cgsp2EventType": cgsp2EventType,
       "cgsp2EventLoggedEvents": cgsp2EventLoggedEvents,
       "cgsp2EventDroppedEvents": cgsp2EventDroppedEvents,
       "cgsp2EventMaxEntries": cgsp2EventMaxEntries,
       "cgsp2EventMaxEntriesAllowed": cgsp2EventMaxEntriesAllowed,
       "cgsp2EventAsTable": cgsp2EventAsTable,
       "cgsp2EventAsTableEntry": cgsp2EventAsTableEntry,
       "cgsp2EventAsName": cgsp2EventAsName,
       "cgsp2EventAsIndex": cgsp2EventAsIndex,
       "cgsp2EventAsText": cgsp2EventAsText,
       "cgsp2EventAsTimestamp": cgsp2EventAsTimestamp,
       "cgsp2EventAspTable": cgsp2EventAspTable,
       "cgsp2EventAspTableEntry": cgsp2EventAspTableEntry,
       "cgsp2EventAspName": cgsp2EventAspName,
       "cgsp2EventAspIndex": cgsp2EventAspIndex,
       "cgsp2EventAspText": cgsp2EventAspText,
       "cgsp2EventAspTimestamp": cgsp2EventAspTimestamp,
       "cgsp2EventMtp3Table": cgsp2EventMtp3Table,
       "cgsp2EventMtp3TableEntry": cgsp2EventMtp3TableEntry,
       "cgsp2EventMtp3Index": cgsp2EventMtp3Index,
       "cgsp2EventMtp3Text": cgsp2EventMtp3Text,
       "cgsp2EventMtp3Timestamp": cgsp2EventMtp3Timestamp,
       "cgsp2EventPcTable": cgsp2EventPcTable,
       "cgsp2EventPcTableEntry": cgsp2EventPcTableEntry,
       "cgsp2EventPc": cgsp2EventPc,
       "cgsp2EventPcIndex": cgsp2EventPcIndex,
       "cgsp2EventPcText": cgsp2EventPcText,
       "cgsp2EventPcTimestamp": cgsp2EventPcTimestamp,
       "cgsp2Qos": cgsp2Qos,
       "cgsp2QosTable": cgsp2QosTable,
       "cgsp2QosTableEntry": cgsp2QosTableEntry,
       "cgsp2QosClass": cgsp2QosClass,
       "cgsp2QosType": cgsp2QosType,
       "cgsp2QosPrecedenceValue": cgsp2QosPrecedenceValue,
       "cgsp2QosIpDscp": cgsp2QosIpDscp,
       "cgsp2QosAclId": cgsp2QosAclId,
       "cgsp2QosRowStatus": cgsp2QosRowStatus,
       "cgsp2LocalPeer": cgsp2LocalPeer,
       "cgsp2LocalPeerTable": cgsp2LocalPeerTable,
       "cgsp2LocalPeerTableEntry": cgsp2LocalPeerTableEntry,
       "cgsp2LocalPeerPort": cgsp2LocalPeerPort,
       "cgsp2LocalPeerSlotNumber": cgsp2LocalPeerSlotNumber,
       "cgsp2LocalPeerRowStatus": cgsp2LocalPeerRowStatus,
       "cgsp2LocalPeerProcessorNumber": cgsp2LocalPeerProcessorNumber,
       "cgsp2LpIpAddrTable": cgsp2LpIpAddrTable,
       "cgsp2LpIpAddrTableEntry": cgsp2LpIpAddrTableEntry,
       "cgsp2LpIpAddressNumber": cgsp2LpIpAddressNumber,
       "cgsp2LpIpAddressType": cgsp2LpIpAddressType,
       "cgsp2LpIpAddress": cgsp2LpIpAddress,
       "cgsp2LpIpAddressRowStatus": cgsp2LpIpAddressRowStatus,
       "cgsp2Mtp3Errors": cgsp2Mtp3Errors,
       "cgsp2Mtp3ErrorsTable": cgsp2Mtp3ErrorsTable,
       "cgsp2Mtp3ErrorsTableEntry": cgsp2Mtp3ErrorsTableEntry,
       "cgsp2Mtp3ErrorsType": cgsp2Mtp3ErrorsType,
       "cgsp2Mtp3ErrorsDescription": cgsp2Mtp3ErrorsDescription,
       "cgsp2Mtp3ErrorsCount": cgsp2Mtp3ErrorsCount,
       "cgsp2Operation": cgsp2Operation,
       "cgsp2OperMtp3Offload": cgsp2OperMtp3Offload,
       "cgsp2OperRedundancy": cgsp2OperRedundancy,
       "cgsp2Context": cgsp2Context,
       "cgsp2ContextTable": cgsp2ContextTable,
       "cgsp2ContextEntry": cgsp2ContextEntry,
       "cgsp2ContextIdentifier": cgsp2ContextIdentifier,
       "cgsp2ContextType": cgsp2ContextType,
       "cgsp2ContextLinksetName": cgsp2ContextLinksetName,
       "cgsp2ContextSlc": cgsp2ContextSlc,
       "cgsp2ContextAsName": cgsp2ContextAsName,
       "cgsp2ContextAspName": cgsp2ContextAspName,
       "cgsp2ContextNetworkName": cgsp2ContextNetworkName,
       "ciscoGsp2MIBConform": ciscoGsp2MIBConform,
       "ciscoGsp2MIBCompliances": ciscoGsp2MIBCompliances,
       "ciscoGsp2MIBCompliance": ciscoGsp2MIBCompliance,
       "ciscoGsp2MIBComplianceRev1": ciscoGsp2MIBComplianceRev1,
       "ciscoGsp2MIBComplianceRev2": ciscoGsp2MIBComplianceRev2,
       "ciscoGsp2MIBComplianceRev3": ciscoGsp2MIBComplianceRev3,
       "ciscoGsp2MIBComplianceRev4": ciscoGsp2MIBComplianceRev4,
       "ciscoGsp2MIBGroups": ciscoGsp2MIBGroups,
       "ciscoGsp2EventsGroup": ciscoGsp2EventsGroup,
       "ciscoGsp2QosGroup": ciscoGsp2QosGroup,
       "ciscoGsp2LocalPeerGroup": ciscoGsp2LocalPeerGroup,
       "ciscoGsp2Mtp3ErrorsGroup": ciscoGsp2Mtp3ErrorsGroup,
       "ciscoGsp2OperationGroup": ciscoGsp2OperationGroup,
       "ciscoGsp2LocalPeerGroupSup1": ciscoGsp2LocalPeerGroupSup1,
       "ciscoGsp2ContextGroup": ciscoGsp2ContextGroup}
)
