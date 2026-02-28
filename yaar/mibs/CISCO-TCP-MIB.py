# SNMP MIB module (CISCO-TCP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-TCP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:08:53 2026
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

(tcpConnEntry,) = mibBuilder.importSymbols(
    "TCP-MIB",
    "tcpConnEntry")


# MODULE-IDENTITY

ciscoTcpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6)
)
if mibBuilder.loadTexts:
    ciscoTcpMIB.setRevisions(
        ("2001-11-12 00:00",
         "1996-12-03 00:00",
         "1994-07-21 00:00")
    )
if mibBuilder.loadTexts:
    ciscoTcpMIB.setLastUpdated("200111120000Z")
if mibBuilder.loadTexts:
    ciscoTcpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoTcpMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoTcpMIB.setDescription("An extension to the IETF MIB module for managing TCP implementations")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoTcpMIBObjects_ObjectIdentity = ObjectIdentity
ciscoTcpMIBObjects = _CiscoTcpMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1)
)
_CiscoTcpConnTable_Object = MibTable
ciscoTcpConnTable = _CiscoTcpConnTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoTcpConnTable.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnTable.setDescription("A table containing TCP connection-specific information.")
_CiscoTcpConnEntry_Object = MibTableRow
ciscoTcpConnEntry = _CiscoTcpConnEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1)
)
if mibBuilder.loadTexts:
    ciscoTcpConnEntry.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnEntry.setDescription("Additional information about a particular current TCP connection beyond that provided by the TCP-MIB tcpConnEntry. An object of this type is transient, in that it ceases to exist when (or soon after) the connection makes the transition to the CLOSED state.")
_CiscoTcpConnInBytes_Type = Counter32
_CiscoTcpConnInBytes_Object = MibTableColumn
ciscoTcpConnInBytes = _CiscoTcpConnInBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 1),
    _CiscoTcpConnInBytes_Type()
)
ciscoTcpConnInBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnInBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnInBytes.setDescription("Number of bytes that have been input on this TCP connection.")
_CiscoTcpConnOutBytes_Type = Counter32
_CiscoTcpConnOutBytes_Object = MibTableColumn
ciscoTcpConnOutBytes = _CiscoTcpConnOutBytes_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 2),
    _CiscoTcpConnOutBytes_Type()
)
ciscoTcpConnOutBytes.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnOutBytes.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnOutBytes.setDescription("Number of bytes that have been output on this TCP connection.")
_CiscoTcpConnInPkts_Type = Counter32
_CiscoTcpConnInPkts_Object = MibTableColumn
ciscoTcpConnInPkts = _CiscoTcpConnInPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 3),
    _CiscoTcpConnInPkts_Type()
)
ciscoTcpConnInPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnInPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnInPkts.setDescription("Number of packets that have been input on this TCP connection.")
_CiscoTcpConnOutPkts_Type = Counter32
_CiscoTcpConnOutPkts_Object = MibTableColumn
ciscoTcpConnOutPkts = _CiscoTcpConnOutPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 4),
    _CiscoTcpConnOutPkts_Type()
)
ciscoTcpConnOutPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnOutPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnOutPkts.setDescription("Number of packets that have been output on this TCP connection.")
_CiscoTcpConnElapsed_Type = TimeTicks
_CiscoTcpConnElapsed_Object = MibTableColumn
ciscoTcpConnElapsed = _CiscoTcpConnElapsed_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 5),
    _CiscoTcpConnElapsed_Type()
)
ciscoTcpConnElapsed.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnElapsed.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnElapsed.setDescription("Amount of time this TCP connection has been established.")
_CiscoTcpConnSRTT_Type = Integer32
_CiscoTcpConnSRTT_Object = MibTableColumn
ciscoTcpConnSRTT = _CiscoTcpConnSRTT_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 6),
    _CiscoTcpConnSRTT_Type()
)
ciscoTcpConnSRTT.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnSRTT.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnSRTT.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoTcpConnSRTT.setDescription("`Smoothed' round-trip time for this TCP connection.")
_CiscoTcpConnRetransPkts_Type = Counter32
_CiscoTcpConnRetransPkts_Object = MibTableColumn
ciscoTcpConnRetransPkts = _CiscoTcpConnRetransPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 7),
    _CiscoTcpConnRetransPkts_Type()
)
ciscoTcpConnRetransPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnRetransPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnRetransPkts.setDescription("The total number of packets retransmitted due to a timeout - that is, the number of TCP segments transmitted containing one or more previously transmitted octets.")
_CiscoTcpConnFastRetransPkts_Type = Counter32
_CiscoTcpConnFastRetransPkts_Object = MibTableColumn
ciscoTcpConnFastRetransPkts = _CiscoTcpConnFastRetransPkts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 8),
    _CiscoTcpConnFastRetransPkts_Type()
)
ciscoTcpConnFastRetransPkts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnFastRetransPkts.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnFastRetransPkts.setDescription("The total number of packets retransmitted using an advanced algorithm such as Fast Retransmit or Selective Acknowledgement - that is, the number of TCP segments transmitted containing one or more previously transmitted octets.")
_CiscoTcpConnRto_Type = Integer32
_CiscoTcpConnRto_Object = MibTableColumn
ciscoTcpConnRto = _CiscoTcpConnRto_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 1, 1, 1, 9),
    _CiscoTcpConnRto_Type()
)
ciscoTcpConnRto.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    ciscoTcpConnRto.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpConnRto.setUnits("milliseconds")
if mibBuilder.loadTexts:
    ciscoTcpConnRto.setDescription("The current value used by a TCP implementation for the retransmission timeout.")
_CiscoTcpMIBTraps_ObjectIdentity = ObjectIdentity
ciscoTcpMIBTraps = _CiscoTcpMIBTraps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 2)
)
_CiscoTcpMIBConformance_ObjectIdentity = ObjectIdentity
ciscoTcpMIBConformance = _CiscoTcpMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3)
)
_CiscoTcpMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoTcpMIBCompliances = _CiscoTcpMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 1)
)
_CiscoTcpMIBGroups_ObjectIdentity = ObjectIdentity
ciscoTcpMIBGroups = _CiscoTcpMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 2)
)
tcpConnEntry.registerAugmentions(
    ("CISCO-TCP-MIB",
     "ciscoTcpConnEntry")
)
ciscoTcpConnEntry.setIndexNames(*tcpConnEntry.getIndexNames())

# Managed Objects groups

ciscoTcpMIBGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 2, 1)
)
ciscoTcpMIBGroup.setObjects(
      *(("CISCO-TCP-MIB", "ciscoTcpConnInBytes"),
        ("CISCO-TCP-MIB", "ciscoTcpConnOutBytes"),
        ("CISCO-TCP-MIB", "ciscoTcpConnInPkts"),
        ("CISCO-TCP-MIB", "ciscoTcpConnOutPkts"),
        ("CISCO-TCP-MIB", "ciscoTcpConnElapsed"),
        ("CISCO-TCP-MIB", "ciscoTcpConnSRTT"))
)
if mibBuilder.loadTexts:
    ciscoTcpMIBGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    ciscoTcpMIBGroup.setDescription("A collection of objects providing TCP connection monitoring.")

ciscoTcpMIBGroupRev1 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 2, 2)
)
ciscoTcpMIBGroupRev1.setObjects(
      *(("CISCO-TCP-MIB", "ciscoTcpConnInBytes"),
        ("CISCO-TCP-MIB", "ciscoTcpConnOutBytes"),
        ("CISCO-TCP-MIB", "ciscoTcpConnInPkts"),
        ("CISCO-TCP-MIB", "ciscoTcpConnOutPkts"),
        ("CISCO-TCP-MIB", "ciscoTcpConnElapsed"),
        ("CISCO-TCP-MIB", "ciscoTcpConnSRTT"),
        ("CISCO-TCP-MIB", "ciscoTcpConnRto"),
        ("CISCO-TCP-MIB", "ciscoTcpConnRetransPkts"),
        ("CISCO-TCP-MIB", "ciscoTcpConnFastRetransPkts"))
)
if mibBuilder.loadTexts:
    ciscoTcpMIBGroupRev1.setStatus("current")
if mibBuilder.loadTexts:
    ciscoTcpMIBGroupRev1.setDescription("A collection of objects providing TCP connection monitoring.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoTcpMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 1, 1)
)
ciscoTcpMIBCompliance.setObjects(
    ("CISCO-TCP-MIB", "ciscoTcpMIBGroup")
)
if mibBuilder.loadTexts:
    ciscoTcpMIBCompliance.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    ciscoTcpMIBCompliance.setDescription("The compliance statement for entities which implement the Cisco TCP MIB")

ciscoTcpMIBComplianceRev1 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 6, 3, 1, 2)
)
ciscoTcpMIBComplianceRev1.setObjects(
    ("CISCO-TCP-MIB", "ciscoTcpMIBGroupRev1")
)
if mibBuilder.loadTexts:
    ciscoTcpMIBComplianceRev1.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoTcpMIBComplianceRev1.setDescription("The compliance statement for entities which implement the Cisco TCP MIB")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-TCP-MIB",
    **{"ciscoTcpMIB": ciscoTcpMIB,
       "ciscoTcpMIBObjects": ciscoTcpMIBObjects,
       "ciscoTcpConnTable": ciscoTcpConnTable,
       "ciscoTcpConnEntry": ciscoTcpConnEntry,
       "ciscoTcpConnInBytes": ciscoTcpConnInBytes,
       "ciscoTcpConnOutBytes": ciscoTcpConnOutBytes,
       "ciscoTcpConnInPkts": ciscoTcpConnInPkts,
       "ciscoTcpConnOutPkts": ciscoTcpConnOutPkts,
       "ciscoTcpConnElapsed": ciscoTcpConnElapsed,
       "ciscoTcpConnSRTT": ciscoTcpConnSRTT,
       "ciscoTcpConnRetransPkts": ciscoTcpConnRetransPkts,
       "ciscoTcpConnFastRetransPkts": ciscoTcpConnFastRetransPkts,
       "ciscoTcpConnRto": ciscoTcpConnRto,
       "ciscoTcpMIBTraps": ciscoTcpMIBTraps,
       "ciscoTcpMIBConformance": ciscoTcpMIBConformance,
       "ciscoTcpMIBCompliances": ciscoTcpMIBCompliances,
       "ciscoTcpMIBCompliance": ciscoTcpMIBCompliance,
       "ciscoTcpMIBComplianceRev1": ciscoTcpMIBComplianceRev1,
       "ciscoTcpMIBGroups": ciscoTcpMIBGroups,
       "ciscoTcpMIBGroup": ciscoTcpMIBGroup,
       "ciscoTcpMIBGroupRev1": ciscoTcpMIBGroupRev1}
)
