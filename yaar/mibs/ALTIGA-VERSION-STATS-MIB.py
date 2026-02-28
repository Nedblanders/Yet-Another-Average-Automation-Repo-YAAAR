# SNMP MIB module (ALTIGA-VERSION-STATS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\ALTIGA-VERSION-STATS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:15 2026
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

(alVersionMibModule,) = mibBuilder.importSymbols(
    "ALTIGA-GLOBAL-REG",
    "alVersionMibModule")

(alStatsVersion,
 alVersionGroup) = mibBuilder.importSymbols(
    "ALTIGA-MIB",
    "alStatsVersion",
    "alVersionGroup")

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

altigaVersionStatsMibModule = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 6, 2)
)
if mibBuilder.loadTexts:
    altigaVersionStatsMibModule.setRevisions(
        ("2002-09-05 13:00",)
    )
if mibBuilder.loadTexts:
    altigaVersionStatsMibModule.setLastUpdated("200209051300Z")
if mibBuilder.loadTexts:
    altigaVersionStatsMibModule.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    altigaVersionStatsMibModule.setContactInfo("Cisco Systems 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-cvpn3000@cisco.com")
if mibBuilder.loadTexts:
    altigaVersionStatsMibModule.setDescription("The Altiga (VPN 3000) Version MIB models counters and objects that are of management interest. Acronyms The following acronyms are used in this document: MIB: Management Information Base ")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_AltigaVersionStatsMibConformance_ObjectIdentity = ObjectIdentity
altigaVersionStatsMibConformance = _AltigaVersionStatsMibConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 6, 2, 1)
)
_AltigaVersionStatsMibCompliances_ObjectIdentity = ObjectIdentity
altigaVersionStatsMibCompliances = _AltigaVersionStatsMibCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 6, 2, 1, 1)
)
_AlStatsVersionGlobal_ObjectIdentity = ObjectIdentity
alStatsVersionGlobal = _AlStatsVersionGlobal_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1)
)
_AlVersionMajor_Type = Unsigned32
_AlVersionMajor_Object = MibScalar
alVersionMajor = _AlVersionMajor_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 1),
    _AlVersionMajor_Type()
)
alVersionMajor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionMajor.setStatus("current")
if mibBuilder.loadTexts:
    alVersionMajor.setDescription("The major release number of the VPN 3000 software. In the release identifier 1.4.2, the 1 is the major release number.")
_AlVersionMinor_Type = Unsigned32
_AlVersionMinor_Object = MibScalar
alVersionMinor = _AlVersionMinor_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 2),
    _AlVersionMinor_Type()
)
alVersionMinor.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionMinor.setStatus("current")
if mibBuilder.loadTexts:
    alVersionMinor.setDescription("The minor release number of the VPN 3000 software. In the release identifier 1.4.2, the 4 is the minor release number.")
_AlVersionInt_Type = DisplayString
_AlVersionInt_Object = MibScalar
alVersionInt = _AlVersionInt_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 3),
    _AlVersionInt_Type()
)
alVersionInt.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionInt.setStatus("current")
if mibBuilder.loadTexts:
    alVersionInt.setDescription("The integration string of the VPN 3000 software. In the release identifier 1.4.2, the 2 is the patch release number.")
_AlVersionString_Type = DisplayString
_AlVersionString_Object = MibScalar
alVersionString = _AlVersionString_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 4),
    _AlVersionString_Type()
)
alVersionString.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionString.setStatus("current")
if mibBuilder.loadTexts:
    alVersionString.setDescription("The string representation of the VPN 3000 software version.")
_AlVersionLong_Type = DisplayString
_AlVersionLong_Object = MibScalar
alVersionLong = _AlVersionLong_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 5),
    _AlVersionLong_Type()
)
alVersionLong.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionLong.setStatus("current")
if mibBuilder.loadTexts:
    alVersionLong.setDescription("The long string representation of the VPN 3000 software version.")
_AlVersionShort_Type = DisplayString
_AlVersionShort_Object = MibScalar
alVersionShort = _AlVersionShort_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 6),
    _AlVersionShort_Type()
)
alVersionShort.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionShort.setStatus("current")
if mibBuilder.loadTexts:
    alVersionShort.setDescription("The short string representation of the VPN3000 software version.")
_AlVersionBoot_Type = DisplayString
_AlVersionBoot_Object = MibScalar
alVersionBoot = _AlVersionBoot_Object(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 2, 1, 1, 7),
    _AlVersionBoot_Type()
)
alVersionBoot.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    alVersionBoot.setStatus("current")
if mibBuilder.loadTexts:
    alVersionBoot.setDescription("The version of the Boot image.")

# Managed Objects groups

altigaVersionStatsGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 3076, 2, 1, 1, 1, 1, 2)
)
altigaVersionStatsGroup.setObjects(
      *(("ALTIGA-VERSION-STATS-MIB", "alVersionMajor"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionMinor"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionInt"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionString"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionLong"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionShort"),
        ("ALTIGA-VERSION-STATS-MIB", "alVersionBoot"))
)
if mibBuilder.loadTexts:
    altigaVersionStatsGroup.setStatus("current")
if mibBuilder.loadTexts:
    altigaVersionStatsGroup.setDescription("The objects for the version statistics.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

altigaVersionStatsMibCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 3076, 1, 1, 6, 2, 1, 1, 1)
)
altigaVersionStatsMibCompliance.setObjects(
    ("ALTIGA-VERSION-STATS-MIB", "altigaVersionStatsGroup")
)
if mibBuilder.loadTexts:
    altigaVersionStatsMibCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    altigaVersionStatsMibCompliance.setDescription("The compliance statement for agents which implement the Altiga Version Statistics MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "ALTIGA-VERSION-STATS-MIB",
    **{"altigaVersionStatsMibModule": altigaVersionStatsMibModule,
       "altigaVersionStatsMibConformance": altigaVersionStatsMibConformance,
       "altigaVersionStatsMibCompliances": altigaVersionStatsMibCompliances,
       "altigaVersionStatsMibCompliance": altigaVersionStatsMibCompliance,
       "altigaVersionStatsGroup": altigaVersionStatsGroup,
       "alStatsVersionGlobal": alStatsVersionGlobal,
       "alVersionMajor": alVersionMajor,
       "alVersionMinor": alVersionMinor,
       "alVersionInt": alVersionInt,
       "alVersionString": alVersionString,
       "alVersionLong": alVersionLong,
       "alVersionShort": alVersionShort,
       "alVersionBoot": alVersionBoot}
)
