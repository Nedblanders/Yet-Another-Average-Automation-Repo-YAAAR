# SNMP MIB module (CISCO-NDE-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-NDE-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:52:55 2026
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

ciscoNDEMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226)
)
if mibBuilder.loadTexts:
    ciscoNDEMIB.setRevisions(
        ("2006-03-01 00:00",
         "2005-12-06 00:00",
         "2001-08-08 00:00")
    )
if mibBuilder.loadTexts:
    ciscoNDEMIB.setLastUpdated("200603010000Z")
if mibBuilder.loadTexts:
    ciscoNDEMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoNDEMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoNDEMIB.setDescription("The Netflow Data Export (NDE) MIB provides instrumentation for configuration and operation of the Netflow Data Export feature. A network flow is defined as an unidirectional sequence of packets between a given source and destination endpoints. Network flows are highly granular; flow endpoints are identified both by IP address as well as by transport layer application port numbers. NetFlow also utilizes the IP Protocol type, Type of Service (ToS) and the input interface identifier to uniquely identify flows. Netflow Data Export refers to the export of Netflow Data using UDP packets to Netflow Data Collector(s). A NetFlow Data Collector (NDC) captures, filters, aggregates, and stores the data from multiple NetFlow enabled devices. NDCs provide fast, scalable, and economical Netflow data.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CndeMIBNotifs_ObjectIdentity = ObjectIdentity
cndeMIBNotifs = _CndeMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 0)
)
_CiscoNDEMIBObjects_ObjectIdentity = ObjectIdentity
ciscoNDEMIBObjects = _CiscoNDEMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1)
)
_CndeCollectorConfiguration_ObjectIdentity = ObjectIdentity
cndeCollectorConfiguration = _CndeCollectorConfiguration_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1)
)
_CndeMaxCollectors_Type = Unsigned32
_CndeMaxCollectors_Object = MibScalar
cndeMaxCollectors = _CndeMaxCollectors_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 1),
    _CndeMaxCollectors_Type()
)
cndeMaxCollectors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cndeMaxCollectors.setStatus("current")
if mibBuilder.loadTexts:
    cndeMaxCollectors.setDescription("Maximum number of entries allowed in the cndeCollectorTable. A zero indicates unlimitted number of entries. The agent should set this value during initialization, and the vaule for this object cannot be changed during the system's operation")
_CndeCollectorTable_Object = MibTable
cndeCollectorTable = _CndeCollectorTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2)
)
if mibBuilder.loadTexts:
    cndeCollectorTable.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorTable.setDescription("A control table to configure the NDE collectors. The maximum number of entries is limited by cndeMaxCollectors. The agent sends the NDE packets to each address configured in this table.")
_CndeCollectorEntry_Object = MibTableRow
cndeCollectorEntry = _CndeCollectorEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2, 1)
)
cndeCollectorEntry.setIndexNames(
    (0, "CISCO-NDE-MIB", "cndeCollectorAddressType"),
    (0, "CISCO-NDE-MIB", "cndeCollectorAddress"),
    (0, "CISCO-NDE-MIB", "cndeCollectorPort"),
)
if mibBuilder.loadTexts:
    cndeCollectorEntry.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorEntry.setDescription("A conceptual row in the cndeCollectorEntry.")
_CndeCollectorAddressType_Type = InetAddressType
_CndeCollectorAddressType_Object = MibTableColumn
cndeCollectorAddressType = _CndeCollectorAddressType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2, 1, 1),
    _CndeCollectorAddressType_Type()
)
cndeCollectorAddressType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cndeCollectorAddressType.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorAddressType.setDescription("The type of Internet address used by this entry")


class _CndeCollectorAddress_Type(InetAddress):
    """Custom type cndeCollectorAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(1, 64),
    )


_CndeCollectorAddress_Type.__name__ = "InetAddress"
_CndeCollectorAddress_Object = MibTableColumn
cndeCollectorAddress = _CndeCollectorAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2, 1, 2),
    _CndeCollectorAddress_Type()
)
cndeCollectorAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cndeCollectorAddress.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorAddress.setDescription("The Internet address of the collector. This is the address which the Netflow data is exported to.")


class _CndeCollectorPort_Type(Integer32):
    """Custom type cndeCollectorPort based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 65535),
    )


_CndeCollectorPort_Type.__name__ = "Integer32"
_CndeCollectorPort_Object = MibTableColumn
cndeCollectorPort = _CndeCollectorPort_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2, 1, 3),
    _CndeCollectorPort_Type()
)
cndeCollectorPort.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    cndeCollectorPort.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorPort.setDescription("The transport port of the collector which the Netflow data is exported to.")
_CndeCollectorStatus_Type = RowStatus
_CndeCollectorStatus_Object = MibTableColumn
cndeCollectorStatus = _CndeCollectorStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 1, 1, 2, 1, 4),
    _CndeCollectorStatus_Type()
)
cndeCollectorStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cndeCollectorStatus.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorStatus.setDescription("The status object used to manage the rows in this table.")
_CndeMIBNotifications_ObjectIdentity = ObjectIdentity
cndeMIBNotifications = _CndeMIBNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 2)
)
_CndeMIBConformance_ObjectIdentity = ObjectIdentity
cndeMIBConformance = _CndeMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 3)
)
_CndeMIBCompliances_ObjectIdentity = ObjectIdentity
cndeMIBCompliances = _CndeMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 3, 1)
)
_CndeMIBGroups_ObjectIdentity = ObjectIdentity
cndeMIBGroups = _CndeMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 3, 2)
)

# Managed Objects groups

cndeCollectorConfigurationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 3, 2, 1)
)
cndeCollectorConfigurationGroup.setObjects(
      *(("CISCO-NDE-MIB", "cndeMaxCollectors"),
        ("CISCO-NDE-MIB", "cndeCollectorStatus"))
)
if mibBuilder.loadTexts:
    cndeCollectorConfigurationGroup.setStatus("current")
if mibBuilder.loadTexts:
    cndeCollectorConfigurationGroup.setDescription("A collection of objects for configuring the Netflow Data Export Collectors and ports.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cndeMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 226, 3, 1, 1)
)
cndeMIBCompliance.setObjects(
    ("CISCO-NDE-MIB", "cndeCollectorConfigurationGroup")
)
if mibBuilder.loadTexts:
    cndeMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cndeMIBCompliance.setDescription("The compliance statement for the CISCO-NDE-MIB. Objects used in an INDEX clause normally have a MAX-ACCESS of 'not-accessible', and the SMIv2 does not allow 'not-accessible' objects to be included in a GROUP clause. Consequently, a minimum syntax cannot be specified for them in an OBJECT clause. So, the following minimum compliance is specified within this DESCRIPTION clause: --OBJECT cndeCollectorAddressType --SYNTAX InetAddressType { ipv4(1) } --DESCRIPTION -- An implementation is only required to support IPv4 -- addresses. --OBJECT cndeCollectorAddress --SYNTAX InetAddress { SIZE(4) } --DESCRIPTION -- An implementation is only required to support IPv4 -- addresses. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-NDE-MIB",
    **{"ciscoNDEMIB": ciscoNDEMIB,
       "cndeMIBNotifs": cndeMIBNotifs,
       "ciscoNDEMIBObjects": ciscoNDEMIBObjects,
       "cndeCollectorConfiguration": cndeCollectorConfiguration,
       "cndeMaxCollectors": cndeMaxCollectors,
       "cndeCollectorTable": cndeCollectorTable,
       "cndeCollectorEntry": cndeCollectorEntry,
       "cndeCollectorAddressType": cndeCollectorAddressType,
       "cndeCollectorAddress": cndeCollectorAddress,
       "cndeCollectorPort": cndeCollectorPort,
       "cndeCollectorStatus": cndeCollectorStatus,
       "cndeMIBNotifications": cndeMIBNotifications,
       "cndeMIBConformance": cndeMIBConformance,
       "cndeMIBCompliances": cndeMIBCompliances,
       "cndeMIBCompliance": cndeMIBCompliance,
       "cndeMIBGroups": cndeMIBGroups,
       "cndeCollectorConfigurationGroup": cndeCollectorConfigurationGroup}
)
