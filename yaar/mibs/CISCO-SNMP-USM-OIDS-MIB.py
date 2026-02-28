# SNMP MIB module (CISCO-SNMP-USM-OIDS-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-SNMP-USM-OIDS-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:04:45 2026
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

(ciscoModules,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoModules")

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

ciscoSnmpUsmOidsMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 6)
)
if mibBuilder.loadTexts:
    ciscoSnmpUsmOidsMIB.setRevisions(
        ("2006-02-28 00:00",)
    )
if mibBuilder.loadTexts:
    ciscoSnmpUsmOidsMIB.setLastUpdated("200602280000Z")
if mibBuilder.loadTexts:
    ciscoSnmpUsmOidsMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    ciscoSnmpUsmOidsMIB.setContactInfo(" Cisco Systems Customer Service Postal: 170 W. Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-snmp@cisco.com")
if mibBuilder.loadTexts:
    ciscoSnmpUsmOidsMIB.setDescription("This MIB extends the OID's for SNMP-USM-MIB specified in RFC 3414. The privacy protocol OID's specified herein are intended to be used as values for usmUserPrivProtocol when managing SNMPv3 users via the snmpUsmMIB. This MIB defines the OID's for the following encryption options: * 192 bit key size AES * 256 bit key size AES * 168 bit key size 3DES. OID for 128 bit key size AES encryption is defined in SNMP-USM-AES-MIB as per the RFC 3826.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoSnmpPrivProtocols_ObjectIdentity = ObjectIdentity
ciscoSnmpPrivProtocols = _CiscoSnmpPrivProtocols_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 6, 1)
)
_CusmAESCfb192PrivProtocol_ObjectIdentity = ObjectIdentity
cusmAESCfb192PrivProtocol = _CusmAESCfb192PrivProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 6, 1, 1)
)
_CusmAESCfb256PrivProtocol_ObjectIdentity = ObjectIdentity
cusmAESCfb256PrivProtocol = _CusmAESCfb256PrivProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 6, 1, 2)
)
_Cusm3DES168PrivProtocol_ObjectIdentity = ObjectIdentity
cusm3DES168PrivProtocol = _Cusm3DES168PrivProtocol_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 12, 6, 1, 3)
)

# Managed Objects groups


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-SNMP-USM-OIDS-MIB",
    **{"ciscoSnmpUsmOidsMIB": ciscoSnmpUsmOidsMIB,
       "ciscoSnmpPrivProtocols": ciscoSnmpPrivProtocols,
       "cusmAESCfb192PrivProtocol": cusmAESCfb192PrivProtocol,
       "cusmAESCfb256PrivProtocol": cusmAESCfb256PrivProtocol,
       "cusm3DES168PrivProtocol": cusm3DES168PrivProtocol}
)
