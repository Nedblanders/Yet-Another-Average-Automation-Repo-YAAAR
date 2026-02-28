# SNMP MIB module (CISCO-GPRS-ISGSN-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-GPRS-ISGSN-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:04 2026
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

ciscoGprsIsgsnMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992)
)
if mibBuilder.loadTexts:
    ciscoGprsIsgsnMIB.setLastUpdated("9810150000Z")
if mibBuilder.loadTexts:
    ciscoGprsIsgsnMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoGprsIsgsnMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-gprs@cisco.com")
if mibBuilder.loadTexts:
    ciscoGprsIsgsnMIB.setDescription("The MIB Module for managing the General Packet Radio Service(GPRS) iSGSN protocol on Servicing GPRS Support Node (SGSN). In the Alcatel/Cisco SGSN architecture, a Telecom part (T-unit) and Datacom part (D-unit) have been defined. The Datacom part is in charge of managing the Gn interface with the GPRS backbone. The Telecom part is in charge of managing the Gb interface with the BSS. The iSGSN protocol is the high layer protocol of the interface between the Datacom part and Telecom part. It supports the relay function between the Gb and Gn protocol stacks, and intra SGSN nodes management. ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoGprsIsgsnMIBObjects_ObjectIdentity = ObjectIdentity
ciscoGprsIsgsnMIBObjects = _CiscoGprsIsgsnMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1)
)
_CiscoGprsIsgsnStats_ObjectIdentity = ObjectIdentity
ciscoGprsIsgsnStats = _CiscoGprsIsgsnStats_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1)
)
_CgprsIsgsnRxPacketCountFromTnode_Type = Counter32
_CgprsIsgsnRxPacketCountFromTnode_Object = MibScalar
cgprsIsgsnRxPacketCountFromTnode = _CgprsIsgsnRxPacketCountFromTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 1),
    _CgprsIsgsnRxPacketCountFromTnode_Type()
)
cgprsIsgsnRxPacketCountFromTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnRxPacketCountFromTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnRxPacketCountFromTnode.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsIsgsnRxPacketCountFromTnode.setDescription("Number of packets received from the T-node, by iSGSN protocol component on the D-node. ")
_CgprsIsgsnTxPacketCountToTnode_Type = Counter32
_CgprsIsgsnTxPacketCountToTnode_Object = MibScalar
cgprsIsgsnTxPacketCountToTnode = _CgprsIsgsnTxPacketCountToTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 2),
    _CgprsIsgsnTxPacketCountToTnode_Type()
)
cgprsIsgsnTxPacketCountToTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnTxPacketCountToTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnTxPacketCountToTnode.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsIsgsnTxPacketCountToTnode.setDescription("Number of packets transmitted by the D-node iSGSN protocol component, to its peer on the T-node. ")
_CgprsIsgsnRxOctetCountFromTnode_Type = Counter32
_CgprsIsgsnRxOctetCountFromTnode_Object = MibScalar
cgprsIsgsnRxOctetCountFromTnode = _CgprsIsgsnRxOctetCountFromTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 3),
    _CgprsIsgsnRxOctetCountFromTnode_Type()
)
cgprsIsgsnRxOctetCountFromTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnRxOctetCountFromTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnRxOctetCountFromTnode.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsIsgsnRxOctetCountFromTnode.setDescription("Number of octets received from the T-node, by iGSN protocol component on the D-node. ")
_CgprsIsgsnTxOctetCountToTnode_Type = Counter32
_CgprsIsgsnTxOctetCountToTnode_Object = MibScalar
cgprsIsgsnTxOctetCountToTnode = _CgprsIsgsnTxOctetCountToTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 4),
    _CgprsIsgsnTxOctetCountToTnode_Type()
)
cgprsIsgsnTxOctetCountToTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnTxOctetCountToTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnTxOctetCountToTnode.setUnits("bytes")
if mibBuilder.loadTexts:
    cgprsIsgsnTxOctetCountToTnode.setDescription("Number of octets transmitted by the D-node iSGSN protocol component, to its peer on the T-node. ")
_CgprsIsgsnErrorCountRxFromTnode_Type = Counter32
_CgprsIsgsnErrorCountRxFromTnode_Object = MibScalar
cgprsIsgsnErrorCountRxFromTnode = _CgprsIsgsnErrorCountRxFromTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 5),
    _CgprsIsgsnErrorCountRxFromTnode_Type()
)
cgprsIsgsnErrorCountRxFromTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxFromTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxFromTnode.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxFromTnode.setDescription("Number of errors due to illegal or bad packets received from the T-node, by iSGSN protocol component on the D-node. ")
_CgprsIsgsnErrorCountRxToTnode_Type = Counter32
_CgprsIsgsnErrorCountRxToTnode_Object = MibScalar
cgprsIsgsnErrorCountRxToTnode = _CgprsIsgsnErrorCountRxToTnode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 1, 1, 6),
    _CgprsIsgsnErrorCountRxToTnode_Type()
)
cgprsIsgsnErrorCountRxToTnode.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxToTnode.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxToTnode.setUnits("packets")
if mibBuilder.loadTexts:
    cgprsIsgsnErrorCountRxToTnode.setDescription("Number of errors attributable to the transmision of bad or illegal packets transmitted by the D-node iSGSN protocol component, to its peer on the T-node. ")
_CiscoGprsIsgsnConformances_ObjectIdentity = ObjectIdentity
ciscoGprsIsgsnConformances = _CiscoGprsIsgsnConformances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 3)
)
_CgprsIsgsnGroups_ObjectIdentity = ObjectIdentity
cgprsIsgsnGroups = _CgprsIsgsnGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 3, 1)
)
_CgprsIsgsnCompliances_ObjectIdentity = ObjectIdentity
cgprsIsgsnCompliances = _CgprsIsgsnCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 3, 2)
)

# Managed Objects groups

cgprsIsgsnStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 3, 1, 1)
)
cgprsIsgsnStatsGroup.setObjects(
      *(("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnRxPacketCountFromTnode"),
        ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnTxPacketCountToTnode"),
        ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnRxOctetCountFromTnode"),
        ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnTxOctetCountToTnode"),
        ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnErrorCountRxFromTnode"),
        ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnErrorCountRxToTnode"))
)
if mibBuilder.loadTexts:
    cgprsIsgsnStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    cgprsIsgsnStatsGroup.setDescription(" A collection of statistics for ISGSN. ")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cgprsIsgsnCompliance1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 9992, 3, 2, 1)
)
cgprsIsgsnCompliance1.setObjects(
    ("CISCO-GPRS-ISGSN-MIB", "cgprsIsgsnStatsGroup")
)
if mibBuilder.loadTexts:
    cgprsIsgsnCompliance1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cgprsIsgsnCompliance1.setDescription(" The compliance statement for the system that supports ISGSN protocol. ")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-GPRS-ISGSN-MIB",
    **{"ciscoGprsIsgsnMIB": ciscoGprsIsgsnMIB,
       "ciscoGprsIsgsnMIBObjects": ciscoGprsIsgsnMIBObjects,
       "ciscoGprsIsgsnStats": ciscoGprsIsgsnStats,
       "cgprsIsgsnRxPacketCountFromTnode": cgprsIsgsnRxPacketCountFromTnode,
       "cgprsIsgsnTxPacketCountToTnode": cgprsIsgsnTxPacketCountToTnode,
       "cgprsIsgsnRxOctetCountFromTnode": cgprsIsgsnRxOctetCountFromTnode,
       "cgprsIsgsnTxOctetCountToTnode": cgprsIsgsnTxOctetCountToTnode,
       "cgprsIsgsnErrorCountRxFromTnode": cgprsIsgsnErrorCountRxFromTnode,
       "cgprsIsgsnErrorCountRxToTnode": cgprsIsgsnErrorCountRxToTnode,
       "ciscoGprsIsgsnConformances": ciscoGprsIsgsnConformances,
       "cgprsIsgsnGroups": cgprsIsgsnGroups,
       "cgprsIsgsnStatsGroup": cgprsIsgsnStatsGroup,
       "cgprsIsgsnCompliances": cgprsIsgsnCompliances,
       "cgprsIsgsnCompliance1": cgprsIsgsnCompliance1}
)
