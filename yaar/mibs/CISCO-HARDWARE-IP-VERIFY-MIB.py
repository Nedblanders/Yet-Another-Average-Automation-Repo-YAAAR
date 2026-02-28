# SNMP MIB module (CISCO-HARDWARE-IP-VERIFY-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-HARDWARE-IP-VERIFY-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:30:52 2026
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

ciscoHardwareIpVerifyMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804)
)
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIB.setRevisions(
        ("2012-09-04 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIB.setLastUpdated("201209040000Z")
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIB.setDescription("This MIB module defines management objects for configuration and monitoring of the Intrusion Detection System (IDS) that checks for IP packet verification. The following terms are used throughout the MIB: IDS: Intrusion Detection System CRC: Cyclic Redundancy Check DF: Don't Fragment ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoHardwareIpVerifyMIBNotifs_ObjectIdentity = ObjectIdentity
ciscoHardwareIpVerifyMIBNotifs = _CiscoHardwareIpVerifyMIBNotifs_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 0)
)
_CiscoHardwareIpVerifyMIBObjects_ObjectIdentity = ObjectIdentity
ciscoHardwareIpVerifyMIBObjects = _CiscoHardwareIpVerifyMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1)
)
_ChivIpVerifyTable_Object = MibTable
chivIpVerifyTable = _ChivIpVerifyTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1)
)
if mibBuilder.loadTexts:
    chivIpVerifyTable.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyTable.setDescription("A list of IDS check configuration and statistical information for each IP type and each IDS check type on the management device.")
_ChivIpVerifyEntry_Object = MibTableRow
chivIpVerifyEntry = _ChivIpVerifyEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1, 1)
)
chivIpVerifyEntry.setIndexNames(
    (0, "CISCO-HARDWARE-IP-VERIFY-MIB", "chivIpVerifyCheckIpType"),
    (0, "CISCO-HARDWARE-IP-VERIFY-MIB", "chivIpVerifyCheckTypeName"),
)
if mibBuilder.loadTexts:
    chivIpVerifyEntry.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyEntry.setDescription("An entry contains the IDS packet check configuration information and the associated counters.")


class _ChivIpVerifyCheckIpType_Type(Integer32):
    """Custom type chivIpVerifyCheckIpType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ipv4", 1),
          ("ipv6", 2))
    )


_ChivIpVerifyCheckIpType_Type.__name__ = "Integer32"
_ChivIpVerifyCheckIpType_Object = MibTableColumn
chivIpVerifyCheckIpType = _ChivIpVerifyCheckIpType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1, 1, 1),
    _ChivIpVerifyCheckIpType_Type()
)
chivIpVerifyCheckIpType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    chivIpVerifyCheckIpType.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyCheckIpType.setDescription("This object indicates the IP address type for IDS packet check.")


class _ChivIpVerifyCheckTypeName_Type(Integer32):
    """Custom type chivIpVerifyCheckTypeName based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7,
              8,
              9,
              10,
              11,
              12,
              13,
              14,
              15,
              16,
              17)
        )
    )
    namedValues = NamedValues(
        *(("addressSrcBroadcast", 1),
          ("addressSrcMulticast", 2),
          ("addressDestZero", 3),
          ("addressIdentical", 4),
          ("addressSrcReserved", 5),
          ("addressClassE", 6),
          ("checksum", 7),
          ("protocol", 8),
          ("fragment", 9),
          ("lengthMinimum", 10),
          ("lengthConsistent", 11),
          ("lengthMaximumFragment", 12),
          ("lengthMaximumUdp", 13),
          ("lengthMaximumTcp", 14),
          ("tcpFlags", 15),
          ("tcpTinyFlags", 16),
          ("version", 17))
    )


_ChivIpVerifyCheckTypeName_Type.__name__ = "Integer32"
_ChivIpVerifyCheckTypeName_Object = MibTableColumn
chivIpVerifyCheckTypeName = _ChivIpVerifyCheckTypeName_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1, 1, 2),
    _ChivIpVerifyCheckTypeName_Type()
)
chivIpVerifyCheckTypeName.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    chivIpVerifyCheckTypeName.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyCheckTypeName.setDescription("This object indicates the IDS packet check type which can be configured on the device. Each check type is a specific criteria. Those IP packets that matches the certain criteria are dropped. addressSrcBroadcast(1) Drop the IPv4 packet if the source address is a broadcast IPv4 address. addressSrcMulticast(2) Drop the IPv4 packet if the source address is a multicast IPv4 address. addressDestZero(3) Drop the IPv4 packet if the destination address is 0.0.0.0. addressIdentical(4) Drop the IPv4 packet if the source IPv4 address is identical to destination IPv4 address. addressSrcReserved(5) Drop the IPv4 packet if the source address is a reserved IPv4 address. addressClassE(6) Drop the IPv4 packet if either the source address or destination address is a class E IPv4 address. checksum(7) Drops the IPv4 packet if its checksum is invalid. protocol(8) Drop the IPv4 packet if the packet fragment has an invalid IP protocol number fragment(9) Drop the IPv4 packet if the packet fragment has a nonzero offset and the DF bit is active. lengthMinimum(10) Drop the IPv4 packet if the Ethernet frame length is less than the IP packet length plus four octets (the CRC length). lengthConsistent(11) Drop the IPv4 or IPv6 packet where the Ethernet frame size is greater than or equal to the IP packet length plus the Ethernet header. lengthMaximumFragment(12) Drop the IPv4 or IPv6 packet if the maximum fragment offset is greater than 65536. lengthMaximumUdp(13) Drop the IPv4 or IPv6 packet if the IP payload length is less than the UDP packet length. lengthMaximumTcp(14) Drop the IPv4 or IPv6 packet if the TCP length is greater than the IP payload length. tcpFlags(15) Drop the IPv4 packet if verification of TCP packet header fails. tcpTinyFlags(16) Drop the IPv4 or IPv6 packet if the IP fragment offset is 1, or if the IP fragment offset is 0 and the IP payload length is less than 16. version(17) Drop the IPv4 packet if the Ethertype is not set to 4 (IPv4); and drops the IPv6 packet if the Ethertype is not set to 6 (IPv6).")


class _ChivIpVerifyCheckStatus_Type(Integer32):
    """Custom type chivIpVerifyCheckStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("disabled", 1),
          ("enabled", 2))
    )


_ChivIpVerifyCheckStatus_Type.__name__ = "Integer32"
_ChivIpVerifyCheckStatus_Object = MibTableColumn
chivIpVerifyCheckStatus = _ChivIpVerifyCheckStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1, 1, 3),
    _ChivIpVerifyCheckStatus_Type()
)
chivIpVerifyCheckStatus.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    chivIpVerifyCheckStatus.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyCheckStatus.setDescription("This object specifies the IDS packet check configuration status.")
_ChivIpVerifyPacketsDropped_Type = Counter64
_ChivIpVerifyPacketsDropped_Object = MibTableColumn
chivIpVerifyPacketsDropped = _ChivIpVerifyPacketsDropped_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 1, 1, 1, 4),
    _ChivIpVerifyPacketsDropped_Type()
)
chivIpVerifyPacketsDropped.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    chivIpVerifyPacketsDropped.setStatus("current")
if mibBuilder.loadTexts:
    chivIpVerifyPacketsDropped.setDescription("This object indicates the number of packets which has been dropped.")
_CiscoHardwareIpVerifyMIBConform_ObjectIdentity = ObjectIdentity
ciscoHardwareIpVerifyMIBConform = _CiscoHardwareIpVerifyMIBConform_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 2)
)
_CiscoHardwareIpVerifyMIBCompliances_ObjectIdentity = ObjectIdentity
ciscoHardwareIpVerifyMIBCompliances = _CiscoHardwareIpVerifyMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 2, 1)
)
_CiscoHardwareIpVerifyMIBGroups_ObjectIdentity = ObjectIdentity
ciscoHardwareIpVerifyMIBGroups = _CiscoHardwareIpVerifyMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 2, 2)
)

# Managed Objects groups

ciscoHardwareIpVerifyMIBStatisticGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 2, 2, 1)
)
ciscoHardwareIpVerifyMIBStatisticGroup.setObjects(
      *(("CISCO-HARDWARE-IP-VERIFY-MIB", "chivIpVerifyCheckStatus"),
        ("CISCO-HARDWARE-IP-VERIFY-MIB", "chivIpVerifyPacketsDropped"))
)
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIBStatisticGroup.setStatus("current")
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIBStatisticGroup.setDescription("A collection of objects that provides configuration and statistical information for IDS packet check.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

ciscoHardwareIpVerifyMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 804, 2, 1, 1)
)
ciscoHardwareIpVerifyMIBCompliance.setObjects(
    ("CISCO-HARDWARE-IP-VERIFY-MIB", "ciscoHardwareIpVerifyMIBStatisticGroup")
)
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIBCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoHardwareIpVerifyMIBCompliance.setDescription("The compliance statement for the CISCO-HARDWARE-IP-VERIFY-MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-HARDWARE-IP-VERIFY-MIB",
    **{"ciscoHardwareIpVerifyMIB": ciscoHardwareIpVerifyMIB,
       "ciscoHardwareIpVerifyMIBNotifs": ciscoHardwareIpVerifyMIBNotifs,
       "ciscoHardwareIpVerifyMIBObjects": ciscoHardwareIpVerifyMIBObjects,
       "chivIpVerifyTable": chivIpVerifyTable,
       "chivIpVerifyEntry": chivIpVerifyEntry,
       "chivIpVerifyCheckIpType": chivIpVerifyCheckIpType,
       "chivIpVerifyCheckTypeName": chivIpVerifyCheckTypeName,
       "chivIpVerifyCheckStatus": chivIpVerifyCheckStatus,
       "chivIpVerifyPacketsDropped": chivIpVerifyPacketsDropped,
       "ciscoHardwareIpVerifyMIBConform": ciscoHardwareIpVerifyMIBConform,
       "ciscoHardwareIpVerifyMIBCompliances": ciscoHardwareIpVerifyMIBCompliances,
       "ciscoHardwareIpVerifyMIBCompliance": ciscoHardwareIpVerifyMIBCompliance,
       "ciscoHardwareIpVerifyMIBGroups": ciscoHardwareIpVerifyMIBGroups,
       "ciscoHardwareIpVerifyMIBStatisticGroup": ciscoHardwareIpVerifyMIBStatisticGroup}
)
