# SNMP MIB module (CISCO-IETF-VPLS-LDP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-IETF-VPLS-LDP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 18:34:32 2026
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

(cvplsConfigIndex,
 cvplsPwBindIndex) = mibBuilder.importSymbols(
    "CISCO-IETF-VPLS-GENERIC-MIB",
    "cvplsConfigIndex",
    "cvplsPwBindIndex")

(ciscoExperiment,) = mibBuilder.importSymbols(
    "CISCO-SMI",
    "ciscoExperiment")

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
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "TextualConvention",
    "TruthValue")

(VPNId,) = mibBuilder.importSymbols(
    "VPN-TC-STD-MIB",
    "VPNId")


# MODULE-IDENTITY

cvplsLdpMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 141)
)
if mibBuilder.loadTexts:
    cvplsLdpMIB.setRevisions(
        ("2007-11-22 12:00",)
    )
if mibBuilder.loadTexts:
    cvplsLdpMIB.setLastUpdated("200711221200Z")
if mibBuilder.loadTexts:
    cvplsLdpMIB.setOrganization("Cisco Systems, Inc.")
if mibBuilder.loadTexts:
    cvplsLdpMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-l2vpn@cisco.com")
if mibBuilder.loadTexts:
    cvplsLdpMIB.setDescription("This MIB module contains managed object definitions for LDP signalled Virtual Private LAN Services as in [L2VPN-VPLS-LDP] This MIB module enables the use of any underlying Pseudo Wire network. This MIB is based on the following IETF document. http://www1.tools.ietf.org/html/draft-nadeau-l2vpn-vpls-mib-03")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CvplsLdpObjects_ObjectIdentity = ObjectIdentity
cvplsLdpObjects = _CvplsLdpObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1)
)
_CvplsLdpConfigTable_Object = MibTable
cvplsLdpConfigTable = _CvplsLdpConfigTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 1)
)
if mibBuilder.loadTexts:
    cvplsLdpConfigTable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpConfigTable.setDescription("This table specifies information for configuring and monitoring LDP specific parameters for Virtual Private Lan Services(VPLS).")
_CvplsLdpConfigEntry_Object = MibTableRow
cvplsLdpConfigEntry = _CvplsLdpConfigEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 1, 1)
)
cvplsLdpConfigEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
)
if mibBuilder.loadTexts:
    cvplsLdpConfigEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpConfigEntry.setDescription("A row in this table represents LDP specific information for Virtual Private Lan Service(VPLS) in a packet network. It is indexed by cvplsConfigIndex, which uniquely identifies a single VPLS. A row is automatically created when a VPLS service is configured using LDP signalling. None of the read-create objects values can be changed when cvplsRowStatus is in the active(1) state. Changes are allowed when the cvplsRowStatus is in notInService(2) or notReady(3) states only. If the operator need to change one of the values for an active row the cvplsConfigRowStatus should be first changed to notInService(2), the objects may be changed now, and later to active(1) in order to re-initiate the signaling process with the new values in effect.")


class _CvplsLdpConfigMacAddrWithdraw_Type(TruthValue):
    """Custom type cvplsLdpConfigMacAddrWithdraw based on TruthValue"""
    defaultValue = 1


_CvplsLdpConfigMacAddrWithdraw_Type.__name__ = "TruthValue"
_CvplsLdpConfigMacAddrWithdraw_Object = MibTableColumn
cvplsLdpConfigMacAddrWithdraw = _CvplsLdpConfigMacAddrWithdraw_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 1, 1, 1),
    _CvplsLdpConfigMacAddrWithdraw_Type()
)
cvplsLdpConfigMacAddrWithdraw.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsLdpConfigMacAddrWithdraw.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpConfigMacAddrWithdraw.setDescription("This object specifies if MAC address withdrawl is enabled in this service. If this object is true then Mac address withdrawl Learning is enabled. If false, then Mac Learning is disabled.")
_CvplsLdpPwBindTable_Object = MibTable
cvplsLdpPwBindTable = _CvplsLdpPwBindTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 2)
)
if mibBuilder.loadTexts:
    cvplsLdpPwBindTable.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpPwBindTable.setDescription("This table provides LDP specific information for an association between a VPLS service and the corresponding Pseudo Wires. A service can have more than one Pseudo Wire association. Pseudo Wires are defined in the cpwTable.")
_CvplsLdpPwBindEntry_Object = MibTableRow
cvplsLdpPwBindEntry = _CvplsLdpPwBindEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 2, 1)
)
cvplsLdpPwBindEntry.setIndexNames(
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsConfigIndex"),
    (0, "CISCO-IETF-VPLS-GENERIC-MIB", "cvplsPwBindIndex"),
)
if mibBuilder.loadTexts:
    cvplsLdpPwBindEntry.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpPwBindEntry.setDescription("Each row represents an association between a VPLS instance and one or more Pseudo Wires defined in the cpwTable. Each index is unique in describing an entry in this table. However both indexes are required to define the one to many association of service to pseudowire. An entry in this table is instantiated only when LDP signalling is used to configure VPLS service. Each entry in this table provides LDP specific information for the VPlS represented by cvplsConfigIndex.")


class _CvplsLdpPwBindMacAddressLimit_Type(Unsigned32):
    """Custom type cvplsLdpPwBindMacAddressLimit based on Unsigned32"""
    defaultValue = 0

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4294967295),
    )


_CvplsLdpPwBindMacAddressLimit_Type.__name__ = "Unsigned32"
_CvplsLdpPwBindMacAddressLimit_Object = MibTableColumn
cvplsLdpPwBindMacAddressLimit = _CvplsLdpPwBindMacAddressLimit_Object(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 1, 2, 1, 1),
    _CvplsLdpPwBindMacAddressLimit_Type()
)
cvplsLdpPwBindMacAddressLimit.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    cvplsLdpPwBindMacAddressLimit.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpPwBindMacAddressLimit.setDescription("The value of this object specifies the maximum number of learned and static entries allowed in the Forwarding database for this PW Binding. The value 0 means there is no limit for this PW Binding.")
_CvplsLdpConformance_ObjectIdentity = ObjectIdentity
cvplsLdpConformance = _CvplsLdpConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2)
)
_CvplsLdpCompliances_ObjectIdentity = ObjectIdentity
cvplsLdpCompliances = _CvplsLdpCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2, 1)
)
_CvplsLdpGroups_ObjectIdentity = ObjectIdentity
cvplsLdpGroups = _CvplsLdpGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2, 2)
)

# Managed Objects groups

cvplsLdpGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2, 2, 1)
)
cvplsLdpGroup.setObjects(
      *(("CISCO-IETF-VPLS-LDP-MIB", "cvplsLdpConfigMacAddrWithdraw"),
        ("CISCO-IETF-VPLS-LDP-MIB", "cvplsLdpPwBindMacAddressLimit"))
)
if mibBuilder.loadTexts:
    cvplsLdpGroup.setStatus("current")
if mibBuilder.loadTexts:
    cvplsLdpGroup.setDescription("The group of objects supporting management of L2VPN VPLS services using LDP.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

cvplsLdpModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2, 1, 1)
)
cvplsLdpModuleFullCompliance.setObjects(
    ("CISCO-IETF-VPLS-LDP-MIB", "cvplsLdpGroup")
)
if mibBuilder.loadTexts:
    cvplsLdpModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsLdpModuleFullCompliance.setDescription("Compliance requirement for implementations that provide full support for CISCO-IETF-VPLS-LDP-MIB. Such devices can then be monitored and configured using this MIB module.")

cvplsLdpModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 10, 141, 2, 1, 2)
)
cvplsLdpModuleReadOnlyCompliance.setObjects(
    ("CISCO-IETF-VPLS-LDP-MIB", "cvplsLdpGroup")
)
if mibBuilder.loadTexts:
    cvplsLdpModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    cvplsLdpModuleReadOnlyCompliance.setDescription("Compliance requirement for implementations that only provide read-only support for CISCO-IETF-VPLS-LDP-MIB. Such devices can then be monitored but cannot be configured using this MIB modules.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-IETF-VPLS-LDP-MIB",
    **{"cvplsLdpMIB": cvplsLdpMIB,
       "cvplsLdpObjects": cvplsLdpObjects,
       "cvplsLdpConfigTable": cvplsLdpConfigTable,
       "cvplsLdpConfigEntry": cvplsLdpConfigEntry,
       "cvplsLdpConfigMacAddrWithdraw": cvplsLdpConfigMacAddrWithdraw,
       "cvplsLdpPwBindTable": cvplsLdpPwBindTable,
       "cvplsLdpPwBindEntry": cvplsLdpPwBindEntry,
       "cvplsLdpPwBindMacAddressLimit": cvplsLdpPwBindMacAddressLimit,
       "cvplsLdpConformance": cvplsLdpConformance,
       "cvplsLdpCompliances": cvplsLdpCompliances,
       "cvplsLdpModuleFullCompliance": cvplsLdpModuleFullCompliance,
       "cvplsLdpModuleReadOnlyCompliance": cvplsLdpModuleReadOnlyCompliance,
       "cvplsLdpGroups": cvplsLdpGroups,
       "cvplsLdpGroup": cvplsLdpGroup}
)
