# SNMP MIB module (ALTIGA-IP-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-IP-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:03:50 2026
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

(alIpMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alIpMibModule")

(alIpGroup,
 alStatsIp) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alIpGroup",
    "alStatsIp")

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

altigaIpStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 13, 2)
)
if mibBuilder.loadTexts:
    altigaIpStatsMibModule.setRevisions(
        ("2002-09-05 13:00",
         "2002-07-10 00:00")
    )
if mibBuilder.loadTexts:
    altigaIpStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaIpStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaIpStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaIpStatsMibModule.setDescription("The Altiga IP Statistics MIB models counters and objects that are of management interest for IP. Acronyms The following acronyms are used in this document: IP: Internet Protocol LAN: Local-Area Network MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaIpStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaIpStatsMibConformance = _AltigaIpStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 13, 2, 1)
)
_AltigaIpStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaIpStatsMibCompliances = _AltigaIpStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 13, 2, 1, 1)
)
_AlStatsIpGlobal_ObjectIdentity = ObjectIdentity
alStatsIpGlobal = _AlStatsIpGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 8, 1)
)
_AlIpInterfaceStatsTable_Object = MibTable
alIpInterfaceStatsTable = _AlIpInterfaceStatsTable_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 8, 1, 1)
)
if mibBuilder.loadTexts:
    alIpInterfaceStatsTable.setStatus("current")
if mibBuilder.loadTexts:
    alIpInterfaceStatsTable.setDescription("IP Interface Statistics table.")
_AlIpInterfaceStatsEntry_Object = MibTableRow
alIpInterfaceStatsEntry = _AlIpInterfaceStatsEntry_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 8, 1, 1, 1)
)
alIpInterfaceStatsEntry.setIndexNames(
    (0, "ALTIGA-IP-STATS-MIB", "alIpInterfaceStatsIndex"),
)
if mibBuilder.loadTexts:
    alIpInterfaceStatsEntry.setStatus("current")
if mibBuilder.loadTexts:
    alIpInterfaceStatsEntry.setDescription("An entry in the alIpInterfaceStatsTable.")


class _AlIpInterfaceStatsIndex_Type(Integer32):
    """Custom type alIpInterfaceStatsIndex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 2147483647),
    )


_AlIpInterfaceStatsIndex_Type.__name__ = "Integer32"
_AlIpInterfaceStatsIndex_Object = MibTableColumn
alIpInterfaceStatsIndex = _AlIpInterfaceStatsIndex_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 8, 1, 1, 1, 1),
    _AlIpInterfaceStatsIndex_Type()
)
alIpInterfaceStatsIndex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alIpInterfaceStatsIndex.setStatus("current")
if mibBuilder.loadTexts:
    alIpInterfaceStatsIndex.setDescription("The ifIndex of this row.")


class _AlIpInterfaceStatsCurrentDuplex_Type(Integer32):
    """Custom type alIpInterfaceStatsCurrentDuplex based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("full", 2),
          ("half", 3))
    )


_AlIpInterfaceStatsCurrentDuplex_Type.__name__ = "Integer32"
_AlIpInterfaceStatsCurrentDuplex_Object = MibTableColumn
alIpInterfaceStatsCurrentDuplex = _AlIpInterfaceStatsCurrentDuplex_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 8, 1, 1, 1, 2),
    _AlIpInterfaceStatsCurrentDuplex_Type()
)
alIpInterfaceStatsCurrentDuplex.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alIpInterfaceStatsCurrentDuplex.setStatus("current")
if mibBuilder.loadTexts:
    alIpInterfaceStatsCurrentDuplex.setDescription("The current LAN duplex mode for this interface.")

# Managed Objects groups

altigaIpStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 8, 2)
)
altigaIpStatsGroup.setObjects(
      *(("ALTIGA-IP-STATS-MIB", "alIpInterfaceStatsIndex"),
        ("ALTIGA-IP-STATS-MIB", "alIpInterfaceStatsCurrentDuplex"))
)
if mibBuilder.loadTexts:
    altigaIpStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaIpStatsGroup.setDescription("The objects for Ip Statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaIpStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 13, 2, 1, 1, 1)
)
altigaIpStatsMibCompliance.setObjects(
    ("ALTIGA-IP-STATS-MIB", "altigaIpStatsGroup")
)
if mibBuilder.loadTexts:
    altigaIpStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaIpStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga IP Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-IP-STATS-MIB",
    **{"altigaIpStatsMibModule": altigaIpStatsMibModule,
       "altigaIpStatsMibConformance": altigaIpStatsMibConformance,
       "altigaIpStatsMibCompliances": altigaIpStatsMibCompliances,
       "altigaIpStatsMibCompliance": altigaIpStatsMibCompliance,
       "altigaIpStatsGroup": altigaIpStatsGroup,
       "alStatsIpGlobal": alStatsIpGlobal,
       "alIpInterfaceStatsTable": alIpInterfaceStatsTable,
       "alIpInterfaceStatsEntry": alIpInterfaceStatsEntry,
       "alIpInterfaceStatsIndex": alIpInterfaceStatsIndex,
       "alIpInterfaceStatsCurrentDuplex": alIpInterfaceStatsCurrentDuplex}
)
