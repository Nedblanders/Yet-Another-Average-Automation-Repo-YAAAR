# SNMP MIB module (CISCO-SSL-PROXY-CAPABILITY) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SSL-PROXY-CAPABILITY.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:05:26 2026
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

ciscoSslProxyCapability = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 7, 364)
)
if mibBuilder.loadTexts:
    ciscoSslProxyCapability.setRevisions(
        ("2008-04-08 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSslProxyCapability.setLastUpdated("200804080000Z")
if mibBuilder.loadTexts:
    ciscoSslProxyCapability.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSslProxyCapability.setContactInfo("Cisco Systems Customer Service Postal: 170 West Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com, cs-ssl@cisco.com")
if mibBuilder.loadTexts:
    ciscoSslProxyCapability.setDescription("Agent capabilities for the CISCO-SSL-PROXY-MIB")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs


# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities

ciscoSslProxyCapCat6KV02R01 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 364, 1)
)
if mibBuilder.loadTexts:
    ciscoSslProxyCapCat6KV02R01.setProductRelease("Cisco Catalyst 6000 SSL Module Release 2.1")
if mibBuilder.loadTexts:
    ciscoSslProxyCapCat6KV02R01.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSslProxyCapCat6KV02R01.setDescription("MIB Agent Capability of Cisco Catalyst 6000 SSL Module Release 2.1")

ciscoSslProxyCapACSWV03RA3006 = AgentCapabilities(
    (1, 3, 6, 1, 4, 1, 9, 7, 364, 2)
)
if mibBuilder.loadTexts:
    ciscoSslProxyCapACSWV03RA3006.setProductRelease("ACSW (Application Control Software) 3.0(0)A3(0.0.6)")
if mibBuilder.loadTexts:
    ciscoSslProxyCapACSWV03RA3006.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    ciscoSslProxyCapACSWV03RA3006.setDescription("ACSW (Application Control Software) 3.0(0)A3(0.0.6) CISCO-SSL-PROXY-MIB capabilities")


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SSL-PROXY-CAPABILITY",
    **{"ciscoSslProxyCapability": ciscoSslProxyCapability,
       "ciscoSslProxyCapCat6KV02R01": ciscoSslProxyCapCat6KV02R01,
       "ciscoSslProxyCapACSWV03RA3006": ciscoSslProxyCapACSWV03RA3006}
)
