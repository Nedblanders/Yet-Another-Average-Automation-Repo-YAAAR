# SNMP MIB module (CISCO-VLAN-TRANSLATION-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-TRANSLATION-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:37 2026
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

(ciscoAgentCapability,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoAgentCapability")

(AgentCapabilities,
 ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
    "AgentCapabilities",
    "ModuleCompliance",
    "NotificationGroup")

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

ciscoVlanTranslationCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 405)
)
if mibBuilder.loadTexts:
    ciscoVlanTranslationCapability.setRevisions(
        ("2012-01-09 00:00",
         "2006-02-08 00:00",
         "2004-08-11 00:00",
         "2004-06-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVlanTranslationCapability.setLastUpdated("201201090000Z")
if mibBuilder.loadTexts:
    ciscoVlanTranslationCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoVlanTranslationCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanTranslationCapability.setDescription("The capabilities description of CISCO-VLAN-TRANSLATION-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

cVlanTranslationCapCatOSV08R0401 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 405, 1)
)
if mibBuilder.loadTexts:
    cVlanTranslationCapCatOSV08R0401.setProductRelease("Cisco CatOS 8.4(1).")
if mibBuilder.loadTexts:
    cVlanTranslationCapCatOSV08R0401.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVlanTranslationCapCatOSV08R0401.setDescription("CISCO-VLAN-TRANSLATION-MIB capabilities.")

cVlanTransCapV12R0218SXEPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 405, 2)
)
if mibBuilder.loadTexts:
    cVlanTransCapV12R0218SXEPCat6K.setProductRelease("""\
Cisco IOS 12.2(18)SXE on Catalyst 6000/6500
                         and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    cVlanTransCapV12R0218SXEPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVlanTransCapV12R0218SXEPCat6K.setDescription("CISCO-VLAN-TRANSLATION-MIB capabilities.")

cVlanTransCapV15R0001SYPCat6kSup2T = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 405, 3)
)
if mibBuilder.loadTexts:
    cVlanTransCapV15R0001SYPCat6kSup2T.setProductRelease("""\
Cisco IOS 15.0(1)SY on Catalyst 6000/6500
                     series devices with Supervisor 2T present.""")
if mibBuilder.loadTexts:
    cVlanTransCapV15R0001SYPCat6kSup2T.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cVlanTransCapV15R0001SYPCat6kSup2T.setDescription("CISCO-VLAN-TRANSLATION-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-TRANSLATION-CAPABILITY",
    **{"ciscoVlanTranslationCapability": ciscoVlanTranslationCapability,
       "cVlanTranslationCapCatOSV08R0401": cVlanTranslationCapCatOSV08R0401,
       "cVlanTransCapV12R0218SXEPCat6K": cVlanTransCapV12R0218SXEPCat6K,
       "cVlanTransCapV15R0001SYPCat6kSup2T": cVlanTransCapV15R0001SYPCat6kSup2T}
)
