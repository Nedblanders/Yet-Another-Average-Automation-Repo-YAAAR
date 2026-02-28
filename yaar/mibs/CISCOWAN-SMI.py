# SNMP MIB module (CISCOWAN-SMI) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCOWAN-SMI.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:04:41 2026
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

(ModuleCompliance,
 NotificationGroup) = mibBuilder.importSymbols(
    "SNMPv2-CONF",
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
 enterprises,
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
    "enterprises",
    "iso")

(DisplayString,
 PhysAddress,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention")


# MODULE-IDENTITY

stratacom = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 351)
)
if mibBuilder.loadTexts:
    stratacom.setRevisions(
        ("2002-05-24 00:00",
         "2000-01-24 00:00")
    )
if mibBuilder.loadTexts:
    stratacom.setLastUpdated("200205240000Z")
if mibBuilder.loadTexts:
    stratacom.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    stratacom.setContactInfo(" Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-wanatm@cisco.com")
if mibBuilder.loadTexts:
    stratacom.setDescription("The Structure of Management Information for the stratacom enterprise.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoWan_ObjectIdentity = ObjectIdentity
ciscoWan = _CiscoWan_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 150)
)
if mibBuilder.loadTexts:
    ciscoWan.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWan.setDescription("ciscoWan is the main subtree for mibs under 'stratacom' enterprise. This is used by MGX product series.")
_CiscoWanAgentCapability_ObjectIdentity = ObjectIdentity
ciscoWanAgentCapability = _CiscoWanAgentCapability_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 351, 160)
)
if mibBuilder.loadTexts:
    ciscoWanAgentCapability.setStatus("current")
if mibBuilder.loadTexts:
    ciscoWanAgentCapability.setDescription("ciscoWanAgentCapability provides a root object identifier from which AGENT-CAPABILITIES values may be assigned.")

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCOWAN-SMI",
    **{"stratacom": stratacom,
       "ciscoWan": ciscoWan,
       "ciscoWanAgentCapability": ciscoWanAgentCapability}
)
