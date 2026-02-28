# SNMP MIB module (CISCO-PORT-SECURITY-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-PORT-SECURITY-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:57:04 2026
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

ciscoPortSecurityCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 393)
)
if mibBuilder.loadTexts:
    ciscoPortSecurityCapability.setRevisions(
        ("2005-07-14 00:00",
         "2004-03-07 00:00")
    )
if mibBuilder.loadTexts:
    ciscoPortSecurityCapability.setLastUpdated("200507140000Z")
if mibBuilder.loadTexts:
    ciscoPortSecurityCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoPortSecurityCapability.setContactInfo(" Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-lan-switch-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoPortSecurityCapability.setDescription("The capabilities description of CISCO-PORT-SECURITY-MIB.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoPortSecurityC6kCapV08R0301 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 393, 1)
)
if mibBuilder.loadTexts:
    ciscoPortSecurityC6kCapV08R0301.setProductRelease("Cisco CatOS 8.3(1) for Catalyst 6500.")
if mibBuilder.loadTexts:
    ciscoPortSecurityC6kCapV08R0301.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPortSecurityC6kCapV08R0301.setDescription("CISCO-PORT-SECURITY-MIB capabilities.")

ciscoPSecureCapV12R0218SXFPCat6K = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 393, 2)
)
if mibBuilder.loadTexts:
    ciscoPSecureCapV12R0218SXFPCat6K.setProductRelease("""\
Cisco IOS 12.2(18)SXF on Catalyst 6000/6500
                        and Cisco 7600 series devices.""")
if mibBuilder.loadTexts:
    ciscoPSecureCapV12R0218SXFPCat6K.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoPSecureCapV12R0218SXFPCat6K.setDescription("CISCO-PORT-SECURITY-MIB capabilities.")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-PORT-SECURITY-CAPABILITY",
    **{"ciscoPortSecurityCapability": ciscoPortSecurityCapability,
       "ciscoPortSecurityC6kCapV08R0301": ciscoPortSecurityC6kCapV08R0301,
       "ciscoPSecureCapV12R0218SXFPCat6K": ciscoPSecureCapV12R0218SXFPCat6K}
)
