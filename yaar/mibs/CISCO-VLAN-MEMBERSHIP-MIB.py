# SNMP MIB module (CISCO-VLAN-MEMBERSHIP-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\CISCO-VLAN-MEMBERSHIP-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:14:34 2026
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

(CiscoPortList,
 CiscoPortListRange) = mibBuilder.importSymbols(
    "CISCO-TC",
    "CiscoPortList",
    "CiscoPortListRange")

(VlanIndex,) = mibBuilder.importSymbols(
    "CISCO-VTP-MIB",
    "VlanIndex")

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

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
 RowStatus,
 TextualConvention,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TruthValue")


# MODULE-IDENTITY

ciscoVlanMembershipMIB = ModuleIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68)
)
if mibBuilder.loadTexts:
    ciscoVlanMembershipMIB.setRevisions(
        ("2007-12-14 00:00",
         "2004-07-16 00:00",
         "2004-04-07 00:00",
         "2003-10-10 00:00",
         "2003-06-05 00:00",
         "2002-03-28 00:00",
         "2001-05-01 00:00",
         "2001-01-30 00:00",
         "2000-01-06 00:00",
         "1999-01-18 00:00",
         "1996-12-06 00:00")
    )
if mibBuilder.loadTexts:
    ciscoVlanMembershipMIB.setLastUpdated("200712140000Z")
if mibBuilder.loadTexts:
    ciscoVlanMembershipMIB.setOrganization("Cisco Systems Inc.")
if mibBuilder.loadTexts:
    ciscoVlanMembershipMIB.setContactInfo("Cisco Systems Customer Service Postal: 170 W Tasman Drive San Jose, CA 95134 USA Tel: +1 800 553-NETS E-mail: cs-vlans@cisco.com")
if mibBuilder.loadTexts:
    ciscoVlanMembershipMIB.setDescription("The MIB module for the management of the VLAN Membership within the frame work of Cisco VLAN Architecture, v 2.0 by Keith McCloghrie. The MIB provides information on VLAN Membership Policy Servers used by a device and VLAN membership assignments of non-trunk bridge ports of the device.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_CiscoVlanMembershipMIBObjects_ObjectIdentity = ObjectIdentity
ciscoVlanMembershipMIBObjects = _CiscoVlanMembershipMIBObjects_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1)
)
_VmVmps_ObjectIdentity = ObjectIdentity
vmVmps = _VmVmps_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1)
)
_VmVmpsVQPVersion_Type = Integer32
_VmVmpsVQPVersion_Object = MibScalar
vmVmpsVQPVersion = _VmVmpsVQPVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 1),
    _VmVmpsVQPVersion_Type()
)
vmVmpsVQPVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVmpsVQPVersion.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsVQPVersion.setDescription("The VLAN Query Protocol (VQP) version supported on the device. VQP is the protocol used to query VLAN Membership Policy Server (VMPS) for VLAN membership assignments of dynamic VLAN ports. A VMPS provides VLAN membership policy assignments based on the content of the packets received on a port.")


class _VmVmpsRetries_Type(Integer32):
    """Custom type vmVmpsRetries based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 10),
    )


_VmVmpsRetries_Type.__name__ = "Integer32"
_VmVmpsRetries_Object = MibScalar
vmVmpsRetries = _VmVmpsRetries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 2),
    _VmVmpsRetries_Type()
)
vmVmpsRetries.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVmpsRetries.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsRetries.setDescription("The number of retries for VQP requests to a VMPS before using the next available VMPS.")


class _VmVmpsReconfirmInterval_Type(Integer32):
    """Custom type vmVmpsReconfirmInterval based on Integer32"""
    defaultValue = 60

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 120),
    )


_VmVmpsReconfirmInterval_Type.__name__ = "Integer32"
_VmVmpsReconfirmInterval_Object = MibScalar
vmVmpsReconfirmInterval = _VmVmpsReconfirmInterval_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 3),
    _VmVmpsReconfirmInterval_Type()
)
vmVmpsReconfirmInterval.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVmpsReconfirmInterval.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsReconfirmInterval.setUnits("Minutes")
if mibBuilder.loadTexts:
    vmVmpsReconfirmInterval.setDescription("The switch will reconfirm membership of addresses on each port with VMPS periodically. This object specifies the interval to perform reconfirmation. If the value is set to 0, the switch does not reconfirm membership with VMPS.")


class _VmVmpsReconfirm_Type(Integer32):
    """Custom type vmVmpsReconfirm based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("ready", 1),
          ("execute", 2))
    )


_VmVmpsReconfirm_Type.__name__ = "Integer32"
_VmVmpsReconfirm_Object = MibScalar
vmVmpsReconfirm = _VmVmpsReconfirm_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 4),
    _VmVmpsReconfirm_Type()
)
vmVmpsReconfirm.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVmpsReconfirm.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsReconfirm.setDescription("Setting this object to execute(2) causes the switch to reconfirm membership of every dynamic port. Reading this object always return ready(1).")


class _VmVmpsReconfirmResult_Type(Integer32):
    """Custom type vmVmpsReconfirmResult based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3,
              4,
              5,
              6,
              7)
        )
    )
    namedValues = NamedValues(
        *(("other", 1),
          ("inProgress", 2),
          ("success", 3),
          ("noResponse", 4),
          ("noVmps", 5),
          ("noDynamicPort", 6),
          ("noHostConnected", 7))
    )


_VmVmpsReconfirmResult_Type.__name__ = "Integer32"
_VmVmpsReconfirmResult_Object = MibScalar
vmVmpsReconfirmResult = _VmVmpsReconfirmResult_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 5),
    _VmVmpsReconfirmResult_Type()
)
vmVmpsReconfirmResult.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVmpsReconfirmResult.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsReconfirmResult.setDescription("This object returns the result of the last request that sets vmVmpsReconfirm to execute(2). The semantics of the possible results are as follows: other(1) - none of following inProgress(2) - reconfirm in progress success(3) - reconfirm completed successfully noResponse(4) - reconfirm failed because no VMPS responded noVmps(5) - No VMPS configured noDynamicPort(6) - No dynamic ports configured noHostConnected(7) - No hosts on dynamic ports")
_VmVmpsCurrent_Type = IpAddress
_VmVmpsCurrent_Object = MibScalar
vmVmpsCurrent = _VmVmpsCurrent_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 6),
    _VmVmpsCurrent_Type()
)
vmVmpsCurrent.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVmpsCurrent.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsCurrent.setDescription("This is the IpAddress of the current VMPS used.")
_VmVmpsTable_Object = MibTable
vmVmpsTable = _VmVmpsTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 7)
)
if mibBuilder.loadTexts:
    vmVmpsTable.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsTable.setDescription("A table of VMPS to use. The device will use the the primary VMPS by default. If the device is unable to reach the primary server after vmVmpsRetries retries, it uses the first secondary server in the table until it runs out of secondary servers, in which case it will return to using the primary server. Entries in this table may be created and deleted via this MIB or the management console on a device.")
_VmVmpsEntry_Object = MibTableRow
vmVmpsEntry = _VmVmpsEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 7, 1)
)
vmVmpsEntry.setIndexNames(
    (0, "CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsIpAddress"),
)
if mibBuilder.loadTexts:
    vmVmpsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsEntry.setDescription("An entry (conceptual row) in the vmVmpsTable.")
_VmVmpsIpAddress_Type = IpAddress
_VmVmpsIpAddress_Object = MibTableColumn
vmVmpsIpAddress = _VmVmpsIpAddress_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 7, 1, 1),
    _VmVmpsIpAddress_Type()
)
vmVmpsIpAddress.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVmpsIpAddress.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsIpAddress.setDescription("The Ip Address of the VMPS.")
_VmVmpsPrimary_Type = TruthValue
_VmVmpsPrimary_Object = MibTableColumn
vmVmpsPrimary = _VmVmpsPrimary_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 7, 1, 2),
    _VmVmpsPrimary_Type()
)
vmVmpsPrimary.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmVmpsPrimary.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsPrimary.setDescription("The status of the VMPS. Setting this value to true will make this VMPS the primary server and make the switch use this as the current server. Setting this entry to true causes other rows to transition to false. Attempting to write a value of false after creation will result in a return of bad value. Deleting an entry whose value is true will result in the first entry in the table being set to true.")
_VmVmpsRowStatus_Type = RowStatus
_VmVmpsRowStatus_Object = MibTableColumn
vmVmpsRowStatus = _VmVmpsRowStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 1, 7, 1, 3),
    _VmVmpsRowStatus_Type()
)
vmVmpsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vmVmpsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsRowStatus.setDescription("The status of this conceptual row.")
_VmMembership_ObjectIdentity = ObjectIdentity
vmMembership = _VmMembership_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2)
)
_VmMembershipSummaryTable_Object = MibTable
vmMembershipSummaryTable = _VmMembershipSummaryTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 1)
)
if mibBuilder.loadTexts:
    vmMembershipSummaryTable.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryTable.setDescription("A summary of VLAN membership of non-trunk bridge ports. This is a convenience table for retrieving VLAN membership information. A row is created for a VLAN if: a) the VLAN exists, or b) a port is assigned to a non-existent VLAN. VLAN membership can only be modified via the vmMembershipTable.")
_VmMembershipSummaryEntry_Object = MibTableRow
vmMembershipSummaryEntry = _VmMembershipSummaryEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 1, 1)
)
vmMembershipSummaryEntry.setIndexNames(
    (0, "CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryVlanIndex"),
)
if mibBuilder.loadTexts:
    vmMembershipSummaryEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryEntry.setDescription("An entry (conceptual row) in the vmMembershipSummaryTable.")
_VmMembershipSummaryVlanIndex_Type = VlanIndex
_VmMembershipSummaryVlanIndex_Object = MibTableColumn
vmMembershipSummaryVlanIndex = _VmMembershipSummaryVlanIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 1, 1, 1),
    _VmMembershipSummaryVlanIndex_Type()
)
vmMembershipSummaryVlanIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmMembershipSummaryVlanIndex.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryVlanIndex.setDescription("The VLAN id of the VLAN.")


class _VmMembershipSummaryMemberPorts_Type(OctetString):
    """Custom type vmMembershipSummaryMemberPorts based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VmMembershipSummaryMemberPorts_Type.__name__ = "OctetString"
_VmMembershipSummaryMemberPorts_Object = MibTableColumn
vmMembershipSummaryMemberPorts = _VmMembershipSummaryMemberPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 1, 1, 2),
    _VmMembershipSummaryMemberPorts_Type()
)
vmMembershipSummaryMemberPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmMembershipSummaryMemberPorts.setStatus("deprecated")
if mibBuilder.loadTexts:
    vmMembershipSummaryMemberPorts.setDescription("The set of the device's member ports that belong to the VLAN. Each octet within the value of this object specifies a set of eight ports, with the first octet specifying ports 1 through 8, the second octet specifying ports 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered port, and the least significant bit represents the highest numbered port. Thus, each port of the VLAN is represented by a single bit within the value of this object. If that bit has a value of '1' then that port is included in the set of ports; the port is not included if its bit has a value of '0'. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 1493).")
_VmMembershipSummaryMember2kPorts_Type = CiscoPortList
_VmMembershipSummaryMember2kPorts_Object = MibTableColumn
vmMembershipSummaryMember2kPorts = _VmMembershipSummaryMember2kPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 1, 1, 3),
    _VmMembershipSummaryMember2kPorts_Type()
)
vmMembershipSummaryMember2kPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmMembershipSummaryMember2kPorts.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryMember2kPorts.setDescription("The set of the device's member ports that belong to the VLAN. It has the VLAN membership information of up to 2048 ports with the port number from 1 to 2048. Each octet within the value of this object specifies a set of eight ports, with the first octet specifying ports 1 through 8, the second octet specifying ports 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered port, and the least significant bit represents the highest numbered port. Thus, each port of the VLAN is represented by a single bit within the value of this object. If that bit has a value of '1' then that port is included in the set of ports; the port is not included if its bit has a value of '0'. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 1493).")
_VmMembershipTable_Object = MibTable
vmMembershipTable = _VmMembershipTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2)
)
if mibBuilder.loadTexts:
    vmMembershipTable.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipTable.setDescription("A table for configuring VLAN port membership. There is one row for each bridge port that is assigned to a static or dynamic access port. Trunk ports are not represented in this table. An entry may be created and deleted when ports are created or deleted via SNMP or the management console on a device.")
_VmMembershipEntry_Object = MibTableRow
vmMembershipEntry = _VmMembershipEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1)
)
vmMembershipEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    vmMembershipEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipEntry.setDescription("An entry (conceptual row) in the vmMembershipTable.")


class _VmVlanType_Type(Integer32):
    """Custom type vmVlanType based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("static", 1),
          ("dynamic", 2),
          ("multiVlan", 3))
    )


_VmVlanType_Type.__name__ = "Integer32"
_VmVlanType_Object = MibTableColumn
vmVlanType = _VmVlanType_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 1),
    _VmVlanType_Type()
)
vmVlanType.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlanType.setStatus("current")
if mibBuilder.loadTexts:
    vmVlanType.setDescription("The type of VLAN membership assigned to this port. A port with static vlan membership is assigned to a single VLAN directly. A port with dynamic membership is assigned a single VLAN based on content of packets received on the port and via VQP queries to VMPS. A port with multiVlan membership may be assigned to one or more VLANs directly. A static or dynamic port membership is specified by the value of vmVlan. A multiVlan port membership is specified by the value of vmVlans.")


class _VmVlan_Type(Integer32):
    """Custom type vmVlan based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4095),
    )


_VmVlan_Type.__name__ = "Integer32"
_VmVlan_Object = MibTableColumn
vmVlan = _VmVlan_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 2),
    _VmVlan_Type()
)
vmVlan.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlan.setStatus("current")
if mibBuilder.loadTexts:
    vmVlan.setDescription("The VLAN id of the VLAN the port is assigned to when vmVlanType is set to static or dynamic. This object is not instantiated if not applicable. The value may be 0 if the port is not assigned to a VLAN. If vmVlanType is static, the port is always assigned to a VLAN and the object may not be set to 0. If vmVlanType is dynamic the object's value is 0 if the port is currently not assigned to a VLAN. In addition, the object may be set to 0 only.")


class _VmPortStatus_Type(Integer32):
    """Custom type vmPortStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("inactive", 1),
          ("active", 2),
          ("shutdown", 3))
    )


_VmPortStatus_Type.__name__ = "Integer32"
_VmPortStatus_Object = MibTableColumn
vmPortStatus = _VmPortStatus_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 3),
    _VmPortStatus_Type()
)
vmPortStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmPortStatus.setStatus("current")
if mibBuilder.loadTexts:
    vmPortStatus.setDescription("An indication of the current VLAN status of the port. A status of inactive(1) indicates that a dynamic port does not yet have a VLAN assigned, or a port is assigned to a VLAN that is currently not active. A status of active(2) indicates that the currently assigned VLAN is active. A status of shutdown(3) indicates that the port has been disabled as a result of VQP shutdown response.")


class _VmVlans_Type(OctetString):
    """Custom type vmVlans based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VmVlans_Type.__name__ = "OctetString"
_VmVlans_Object = MibTableColumn
vmVlans = _VmVlans_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 4),
    _VmVlans_Type()
)
vmVlans.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlans.setStatus("current")
if mibBuilder.loadTexts:
    vmVlans.setDescription("The VLAN(s) the port is assigned to when the port's vmVlanType is set to multiVlan. This object is not instantiated if not applicable. The port is always assigned to one or more VLANs and the object may not be set so that there are no vlans assigned. Each octet within the value of this object specifies a set of eight VLANs, with the first octet specifying VLAN id 1 through 8, the second octet specifying VLAN ids 9 through 16, etc. Within each octet, the most significant bit represents the lowest numbered VLAN id, and the least significant bit represents the highest numbered VLAN id. Thus, each VLAN of the port is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the set of VLANs; the VLAN is not included if its bit has a value of '0'.")


class _VmVlans2k_Type(OctetString):
    """Custom type vmVlans2k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VmVlans2k_Type.__name__ = "OctetString"
_VmVlans2k_Object = MibTableColumn
vmVlans2k = _VmVlans2k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 5),
    _VmVlans2k_Type()
)
vmVlans2k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlans2k.setStatus("current")
if mibBuilder.loadTexts:
    vmVlans2k.setDescription("The VLAN(s) the port is assigned to when the port's vmVlanType is set to multiVlan. This object is not instantiated if not applicable. The port is always assigned to one or more VLANs and the object may not be set so that there are no vlans assigned. Each octet within the value of this object specifies a set of eight VLANs, with the first octet specifying VLAN id 1024 through 1031, the second octet specifying VLAN ids 1032 through 1039, etc. Within each octet, the most significant bit represents the lowest numbered VLAN id, and the least significant bit represents the highest numbered VLAN id. Thus, each VLAN of the port is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the set of VLANs; the VLAN is not included if its bit has a value of '0'.")


class _VmVlans3k_Type(OctetString):
    """Custom type vmVlans3k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VmVlans3k_Type.__name__ = "OctetString"
_VmVlans3k_Object = MibTableColumn
vmVlans3k = _VmVlans3k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 6),
    _VmVlans3k_Type()
)
vmVlans3k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlans3k.setStatus("current")
if mibBuilder.loadTexts:
    vmVlans3k.setDescription("The VLAN(s) the port is assigned to when the port's vmVlanType is set to multiVlan. This object is not instantiated if not applicable. The port is always assigned to one or more VLANs and the object may not be set so that there are no vlans assigned. Each octet within the value of this object specifies a set of eight VLANs, with the first octet specifying VLAN id 2048 through 2055, the second octet specifying VLAN ids 2056 through 2063, etc. Within each octet, the most significant bit represents the lowest numbered VLAN id, and the least significant bit represents the highest numbered VLAN id. Thus, each VLAN of the port is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the set of VLANs; the VLAN is not included if its bit has a value of '0'.")


class _VmVlans4k_Type(OctetString):
    """Custom type vmVlans4k based on OctetString"""
    subtypeSpec = OctetString.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 128),
    )


_VmVlans4k_Type.__name__ = "OctetString"
_VmVlans4k_Object = MibTableColumn
vmVlans4k = _VmVlans4k_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 2, 1, 7),
    _VmVlans4k_Type()
)
vmVlans4k.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlans4k.setStatus("current")
if mibBuilder.loadTexts:
    vmVlans4k.setDescription("The VLAN(s) the port is assigned to when the port's vmVlanType is set to multiVlan. This object is not instantiated if not applicable. The port is always assigned to one or more VLANs and the object may not be set so that there are no vlans assigned. Each octet within the value of this object specifies a set of eight VLANs, with the first octet specifying VLAN id 3072 through 3079, the second octet specifying VLAN ids 3040 through 3047, etc. Within each octet, the most significant bit represents the lowest numbered VLAN id, and the least significant bit represents the highest numbered VLAN id. Thus, each VLAN of the port is represented by a single bit within the value of this object. If that bit has a value of '1' then that VLAN is included in the set of VLANs; the VLAN is not included if its bit has a value of '0'.")
_VmMembershipSummaryExtTable_Object = MibTable
vmMembershipSummaryExtTable = _VmMembershipSummaryExtTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 3)
)
if mibBuilder.loadTexts:
    vmMembershipSummaryExtTable.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryExtTable.setDescription("A summary of VLAN membership of non-trunk bridge ports. This table is used for retrieving VLAN membership information for the device which supports dot1dBasePort with value greater than 2048. A row is created for a VLAN and a particular bridge port range, where at least one port in the range is assigned to this VLAN. VLAN membership can only be modified via the vmMembershipTable.")
_VmMembershipSummaryExtEntry_Object = MibTableRow
vmMembershipSummaryExtEntry = _VmMembershipSummaryExtEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 3, 1)
)
vmMembershipSummaryExtEntry.setIndexNames(
    (0, "CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryVlanIndex"),
    (0, "CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipPortRangeIndex"),
)
if mibBuilder.loadTexts:
    vmMembershipSummaryExtEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryExtEntry.setDescription("An entry (conceptual row) in the vmMembershipSummaryExtTable.")
_VmMembershipPortRangeIndex_Type = CiscoPortListRange
_VmMembershipPortRangeIndex_Object = MibTableColumn
vmMembershipPortRangeIndex = _VmMembershipPortRangeIndex_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 3, 1, 1),
    _VmMembershipPortRangeIndex_Type()
)
vmMembershipPortRangeIndex.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vmMembershipPortRangeIndex.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipPortRangeIndex.setDescription("The bridge port range index of this row.")
_VmMembershipSummaryExtPorts_Type = CiscoPortList
_VmMembershipSummaryExtPorts_Object = MibTableColumn
vmMembershipSummaryExtPorts = _VmMembershipSummaryExtPorts_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 3, 1, 2),
    _VmMembershipSummaryExtPorts_Type()
)
vmMembershipSummaryExtPorts.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmMembershipSummaryExtPorts.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipSummaryExtPorts.setDescription("The set of the device's member ports that belong to the VLAN. It has the VLAN membership information of up to 2k ports with the port number starting from the information indicated in vmMembershipPortRangeIndex object of the same row. For example, if the value of vmMembershipPortRangeIndex is 'twoKto4K', the port number indicated in this object starting from 2049 and ending to 4096. A port number is the value of dot1dBasePort for the port in the BRIDGE-MIB (RFC 1493).")


class _VmVlanCreationMode_Type(Integer32):
    """Custom type vmVlanCreationMode based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("automatic", 1),
          ("manual", 2))
    )


_VmVlanCreationMode_Type.__name__ = "Integer32"
_VmVlanCreationMode_Object = MibScalar
vmVlanCreationMode = _VmVlanCreationMode_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 2, 4),
    _VmVlanCreationMode_Type()
)
vmVlanCreationMode.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVlanCreationMode.setStatus("current")
if mibBuilder.loadTexts:
    vmVlanCreationMode.setDescription("This object is used to determine whether or not a non-existing VLAN will be created automatically by the system after assigned to a port. automatic(1): a non-existing VLAN will be created automatically by the system after assigned to a port. manual(2): a non-existing VLAN will not be created automatically by the system and need to be manually created by the users after assigned to a port.")
_VmStatistics_ObjectIdentity = ObjectIdentity
vmStatistics = _VmStatistics_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3)
)
_VmVQPQueries_Type = Counter32
_VmVQPQueries_Object = MibScalar
vmVQPQueries = _VmVQPQueries_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 1),
    _VmVQPQueries_Type()
)
vmVQPQueries.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPQueries.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPQueries.setDescription("The total number of VQP requests sent by this device to all VMPS since last system re-initialization.")
_VmVQPResponses_Type = Counter32
_VmVQPResponses_Object = MibScalar
vmVQPResponses = _VmVQPResponses_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 2),
    _VmVQPResponses_Type()
)
vmVQPResponses.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPResponses.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPResponses.setDescription("The number of VQP responses received by this device from all VMPS since last system re-initialization.")
_VmVmpsChanges_Type = Counter32
_VmVmpsChanges_Object = MibScalar
vmVmpsChanges = _VmVmpsChanges_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 3),
    _VmVmpsChanges_Type()
)
vmVmpsChanges.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVmpsChanges.setStatus("current")
if mibBuilder.loadTexts:
    vmVmpsChanges.setDescription("The number of times, since last system re-initialization, the current VMPS was changed. The current VMPS is changed whenever the VMPS fails to response after vmVmpsRetries of a VQP request.")
_VmVQPShutdown_Type = Counter32
_VmVQPShutdown_Object = MibScalar
vmVQPShutdown = _VmVQPShutdown_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 4),
    _VmVQPShutdown_Type()
)
vmVQPShutdown.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPShutdown.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPShutdown.setDescription("The number of times, since last system re-initialization, a VQP response indicates 'shutdown'. A 'shutdown' response is a result of the membership policy configured at a VMPS by the administrator.")
_VmVQPDenied_Type = Counter32
_VmVQPDenied_Object = MibScalar
vmVQPDenied = _VmVQPDenied_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 5),
    _VmVQPDenied_Type()
)
vmVQPDenied.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPDenied.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPDenied.setDescription("The number of times, since last system re-initialization, a VQP response indicates 'denied'. A 'denied' response is a result of the membership policy configured at a VMPS by the administrator.")
_VmVQPWrongDomain_Type = Counter32
_VmVQPWrongDomain_Object = MibScalar
vmVQPWrongDomain = _VmVQPWrongDomain_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 6),
    _VmVQPWrongDomain_Type()
)
vmVQPWrongDomain.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPWrongDomain.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPWrongDomain.setDescription("The number of times, since last system re-initialization, a VQP response indicates wrong management domain. A wrong management domain response indicates that the VMPS used serves a management domain that is different from the device's management domain.")
_VmVQPWrongVersion_Type = Counter32
_VmVQPWrongVersion_Object = MibScalar
vmVQPWrongVersion = _VmVQPWrongVersion_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 7),
    _VmVQPWrongVersion_Type()
)
vmVQPWrongVersion.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmVQPWrongVersion.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPWrongVersion.setDescription("The number of times, since last system re-initialization, a VQP response indicates wrong VQP version. A wrong VQP version response indicates that the VMPS used supports a VQP version that is different from the device's VQP version.")
_VmInsufficientResources_Type = Counter32
_VmInsufficientResources_Object = MibScalar
vmInsufficientResources = _VmInsufficientResources_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 3, 8),
    _VmInsufficientResources_Type()
)
vmInsufficientResources.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vmInsufficientResources.setStatus("current")
if mibBuilder.loadTexts:
    vmInsufficientResources.setDescription("The number of times, since last system re-initialization, a VQP response indicates insufficient resources. An insufficient resources response indicates that the VMPS used does not have the required resources to verify the membership assignment requested.")
_VmStatus_ObjectIdentity = ObjectIdentity
vmStatus = _VmStatus_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 4)
)
_VmNotificationsEnabled_Type = TruthValue
_VmNotificationsEnabled_Object = MibScalar
vmNotificationsEnabled = _VmNotificationsEnabled_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 4, 1),
    _VmNotificationsEnabled_Type()
)
vmNotificationsEnabled.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmNotificationsEnabled.setStatus("current")
if mibBuilder.loadTexts:
    vmNotificationsEnabled.setDescription("An indication of whether the notifications/traps defined in this MIB are enabled.")
_VmVoiceVlan_ObjectIdentity = ObjectIdentity
vmVoiceVlan = _VmVoiceVlan_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 5)
)
_VmVoiceVlanTable_Object = MibTable
vmVoiceVlanTable = _VmVoiceVlanTable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 5, 1)
)
if mibBuilder.loadTexts:
    vmVoiceVlanTable.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanTable.setDescription("A table for configuring the Voice VLAN-ID for the ports. An entry will exist for each interface which supports Voice Vlan feature.")
_VmVoiceVlanEntry_Object = MibTableRow
vmVoiceVlanEntry = _VmVoiceVlanEntry_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 5, 1, 1)
)
vmVoiceVlanEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
)
if mibBuilder.loadTexts:
    vmVoiceVlanEntry.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanEntry.setDescription("An entry (conceptual row) in the vmVoiceVlanTable. Only interfaces which support Voice Vlan feature are shown.")


class _VmVoiceVlanId_Type(Integer32):
    """Custom type vmVoiceVlanId based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 4096),
    )


_VmVoiceVlanId_Type.__name__ = "Integer32"
_VmVoiceVlanId_Object = MibTableColumn
vmVoiceVlanId = _VmVoiceVlanId_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 5, 1, 1, 1),
    _VmVoiceVlanId_Type()
)
vmVoiceVlanId.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVoiceVlanId.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanId.setDescription("The Voice Vlan ID (VVID) to which this port belongs to. 0 - The CDP packets transmitting through this port would contain Appliance VLAN-ID TLV with value of 0. VoIP and related packets are expected to be sent and received with VLAN-id=0 and an 802.1p priority. 1..4094 - The CDP packets transmitting through this port would contain Appliance VLAN-ID TLV with N. VoIP and related packets are expected to be sent and received with VLAN-id=N and an 802.1p priority. 4095 - The CDP packets transmitting through this port would contain Appliance VLAN-ID TLV with value of 4095. VoIP and related packets are expected to be sent and received untagged without an 802.1p priority. 4096 - The CDP packets transmitting through this port would not include Appliance VLAN-ID TLV; or, if the VVID is not supported on the port, this MIB object will not be configurable and will return 4096.")
_VmVoiceVlanCdpVerifyEnable_Type = TruthValue
_VmVoiceVlanCdpVerifyEnable_Object = MibTableColumn
vmVoiceVlanCdpVerifyEnable = _VmVoiceVlanCdpVerifyEnable_Object(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 1, 5, 1, 1, 2),
    _VmVoiceVlanCdpVerifyEnable_Type()
)
vmVoiceVlanCdpVerifyEnable.setMaxAccess("read-write")
if mibBuilder.loadTexts:
    vmVoiceVlanCdpVerifyEnable.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanCdpVerifyEnable.setDescription("Enable or Disable the feature of CDP message verification of voice VLANs. true - The voice VLAN vmVoiceVlan is enabled only after CDP messages are received from the IP phone. false - The voice VLAN vmVoiceVlan is enabled as soon as the IP phone interface is up. There is no verification needed from CDP messages from the IP phone.")
_VmNotifications_ObjectIdentity = ObjectIdentity
vmNotifications = _VmNotifications_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 2)
)
_VmNotificationsPrefix_ObjectIdentity = ObjectIdentity
vmNotificationsPrefix = _VmNotificationsPrefix_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 2, 0)
)
_VmMIBConformance_ObjectIdentity = ObjectIdentity
vmMIBConformance = _VmMIBConformance_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3)
)
_VmMIBCompliances_ObjectIdentity = ObjectIdentity
vmMIBCompliances = _VmMIBCompliances_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1)
)
_VmMIBGroups_ObjectIdentity = ObjectIdentity
vmMIBGroups = _VmMIBGroups_ObjectIdentity(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2)
)

# Managed Objects groups

vmMembershipGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 1)
)
vmMembershipGroup.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryMemberPorts"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlan"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlanType"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmPortStatus"))
)
if mibBuilder.loadTexts:
    vmMembershipGroup.setStatus("deprecated")
if mibBuilder.loadTexts:
    vmMembershipGroup.setDescription("A collection of objects for displaying and configuring VLAN membership.")

vmVQPClientGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 2)
)
vmVQPClientGroup.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsVQPVersion"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsRetries"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsReconfirm"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsReconfirmInterval"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsReconfirmResult"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsCurrent"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsIpAddress"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsPrimary"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsRowStatus"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPQueries"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPResponses"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsChanges"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPShutdown"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPDenied"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPWrongDomain"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPWrongVersion"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmInsufficientResources"))
)
if mibBuilder.loadTexts:
    vmVQPClientGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmVQPClientGroup.setDescription("A collection of objects for the managing a VQP client.")

vmStatusGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 4)
)
vmStatusGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmNotificationsEnabled")
)
if mibBuilder.loadTexts:
    vmStatusGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmStatusGroup.setDescription("A collection of objects for conveying general status information.")

vmMembershipGroup2 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 5)
)
vmMembershipGroup2.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryMemberPorts"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlan"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlans"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlanType"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmPortStatus"))
)
if mibBuilder.loadTexts:
    vmMembershipGroup2.setStatus("deprecated")
if mibBuilder.loadTexts:
    vmMembershipGroup2.setDescription("A collection of objects for displaying and configuring VLAN membership.")

vm4kVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 6)
)
vm4kVlanGroup.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlans2k"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlans3k"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlans4k"))
)
if mibBuilder.loadTexts:
    vm4kVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    vm4kVlanGroup.setDescription("A collection of objects providing multiVlan information for VLANS with VlanIndex from 1024 to 4095 which are assigned to one port.")

vmVoiceVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 7)
)
vmVoiceVlanGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanId")
)
if mibBuilder.loadTexts:
    vmVoiceVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanGroup.setDescription("A collection of objects providing information of Voice Vlan feature.")

vm1kVlanGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 8)
)
vm1kVlanGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlans")
)
if mibBuilder.loadTexts:
    vm1kVlanGroup.setStatus("current")
if mibBuilder.loadTexts:
    vm1kVlanGroup.setDescription("A collection of objects providing multiVlan information for VLANS with VlanIndex from 0 to 1023 which are assigned to one port.")

vmMembershipGroup3 = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 9)
)
vmMembershipGroup3.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryMember2kPorts"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlan"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlanType"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmPortStatus"))
)
if mibBuilder.loadTexts:
    vmMembershipGroup3.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipGroup3.setDescription("A collection of objects for displaying and configuring VLAN membership.")

vmVoiceVlanExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 10)
)
vmVoiceVlanExtGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanCdpVerifyEnable")
)
if mibBuilder.loadTexts:
    vmVoiceVlanExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmVoiceVlanExtGroup.setDescription("A collection of objects providing the information of CDP verification of Voice Vlan feature.")

vmMembershipExtGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 11)
)
vmMembershipExtGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipSummaryExtPorts")
)
if mibBuilder.loadTexts:
    vmMembershipExtGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmMembershipExtGroup.setDescription("A collection of objects providing information for VLAN membership with bridge port ID greater than 2048.")

vmVlanCreationGroup = ObjectGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 12)
)
vmVlanCreationGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlanCreationMode")
)
if mibBuilder.loadTexts:
    vmVlanCreationGroup.setStatus("current")
if mibBuilder.loadTexts:
    vmVlanCreationGroup.setDescription("A collection of objects for the configuration on VLAN creation mode when assigning a non-existing VLAN to a port.")


# Notification objects

vmVmpsChange = NotificationType(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 2, 0, 1)
)
vmVmpsChange.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsIpAddress")
)
if mibBuilder.loadTexts:
    vmVmpsChange.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vmVmpsChange.setDescription("A VMPS change notification is generated whenever vmVmpsChanges is incremented. The IP address of the new VMPS is sent.")


# Notifications groups

vmVQPNotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 2, 3)
)
vmVQPNotificationsGroup.setObjects(
    ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVmpsChange")
)
if mibBuilder.loadTexts:
    vmVQPNotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vmVQPNotificationsGroup.setDescription("The notification group for a VQP client.")


# Agent capabilities


# Module compliance

vmMIBCompliance = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 1)
)
vmMIBCompliance.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance.setStatus(
        "obsolete"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance2 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 2)
)
vmMIBCompliance2.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup2"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance2.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance2.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance3 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 3)
)
vmMIBCompliance3.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup2"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm4kVlanGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance3.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance3.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance4 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 4)
)
vmMIBCompliance4.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup3"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm1kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm4kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmStatusGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance4.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance4.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance5 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 5)
)
vmMIBCompliance5.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup3"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm1kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm4kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmStatusGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanExtGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance5.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance5.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance6 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 6)
)
vmMIBCompliance6.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup3"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm1kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm4kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmStatusGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanExtGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipExtGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance6.setStatus(
        "deprecated"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance6.setDescription("The compliance statement for entities which implement the VLANs.")

vmMIBCompliance7 = ModuleCompliance(
    (1, 3, 6, 1, 4, 1, 9, 9, 68, 3, 1, 7)
)
vmMIBCompliance7.setObjects(
      *(("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipGroup3"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPClientGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVQPNotificationsGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm1kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vm4kVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmStatusGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVoiceVlanExtGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmMembershipExtGroup"),
        ("CISCO-VLAN-MEMBERSHIP-MIB", "vmVlanCreationGroup"))
)
if mibBuilder.loadTexts:
    vmMIBCompliance7.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vmMIBCompliance7.setDescription("The compliance statement for entities which implement the VLANs.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "CISCO-VLAN-MEMBERSHIP-MIB",
    **{"ciscoVlanMembershipMIB": ciscoVlanMembershipMIB,
       "ciscoVlanMembershipMIBObjects": ciscoVlanMembershipMIBObjects,
       "vmVmps": vmVmps,
       "vmVmpsVQPVersion": vmVmpsVQPVersion,
       "vmVmpsRetries": vmVmpsRetries,
       "vmVmpsReconfirmInterval": vmVmpsReconfirmInterval,
       "vmVmpsReconfirm": vmVmpsReconfirm,
       "vmVmpsReconfirmResult": vmVmpsReconfirmResult,
       "vmVmpsCurrent": vmVmpsCurrent,
       "vmVmpsTable": vmVmpsTable,
       "vmVmpsEntry": vmVmpsEntry,
       "vmVmpsIpAddress": vmVmpsIpAddress,
       "vmVmpsPrimary": vmVmpsPrimary,
       "vmVmpsRowStatus": vmVmpsRowStatus,
       "vmMembership": vmMembership,
       "vmMembershipSummaryTable": vmMembershipSummaryTable,
       "vmMembershipSummaryEntry": vmMembershipSummaryEntry,
       "vmMembershipSummaryVlanIndex": vmMembershipSummaryVlanIndex,
       "vmMembershipSummaryMemberPorts": vmMembershipSummaryMemberPorts,
       "vmMembershipSummaryMember2kPorts": vmMembershipSummaryMember2kPorts,
       "vmMembershipTable": vmMembershipTable,
       "vmMembershipEntry": vmMembershipEntry,
       "vmVlanType": vmVlanType,
       "vmVlan": vmVlan,
       "vmPortStatus": vmPortStatus,
       "vmVlans": vmVlans,
       "vmVlans2k": vmVlans2k,
       "vmVlans3k": vmVlans3k,
       "vmVlans4k": vmVlans4k,
       "vmMembershipSummaryExtTable": vmMembershipSummaryExtTable,
       "vmMembershipSummaryExtEntry": vmMembershipSummaryExtEntry,
       "vmMembershipPortRangeIndex": vmMembershipPortRangeIndex,
       "vmMembershipSummaryExtPorts": vmMembershipSummaryExtPorts,
       "vmVlanCreationMode": vmVlanCreationMode,
       "vmStatistics": vmStatistics,
       "vmVQPQueries": vmVQPQueries,
       "vmVQPResponses": vmVQPResponses,
       "vmVmpsChanges": vmVmpsChanges,
       "vmVQPShutdown": vmVQPShutdown,
       "vmVQPDenied": vmVQPDenied,
       "vmVQPWrongDomain": vmVQPWrongDomain,
       "vmVQPWrongVersion": vmVQPWrongVersion,
       "vmInsufficientResources": vmInsufficientResources,
       "vmStatus": vmStatus,
       "vmNotificationsEnabled": vmNotificationsEnabled,
       "vmVoiceVlan": vmVoiceVlan,
       "vmVoiceVlanTable": vmVoiceVlanTable,
       "vmVoiceVlanEntry": vmVoiceVlanEntry,
       "vmVoiceVlanId": vmVoiceVlanId,
       "vmVoiceVlanCdpVerifyEnable": vmVoiceVlanCdpVerifyEnable,
       "vmNotifications": vmNotifications,
       "vmNotificationsPrefix": vmNotificationsPrefix,
       "vmVmpsChange": vmVmpsChange,
       "vmMIBConformance": vmMIBConformance,
       "vmMIBCompliances": vmMIBCompliances,
       "vmMIBCompliance": vmMIBCompliance,
       "vmMIBCompliance2": vmMIBCompliance2,
       "vmMIBCompliance3": vmMIBCompliance3,
       "vmMIBCompliance4": vmMIBCompliance4,
       "vmMIBCompliance5": vmMIBCompliance5,
       "vmMIBCompliance6": vmMIBCompliance6,
       "vmMIBCompliance7": vmMIBCompliance7,
       "vmMIBGroups": vmMIBGroups,
       "vmMembershipGroup": vmMembershipGroup,
       "vmVQPClientGroup": vmVQPClientGroup,
       "vmVQPNotificationsGroup": vmVQPNotificationsGroup,
       "vmStatusGroup": vmStatusGroup,
       "vmMembershipGroup2": vmMembershipGroup2,
       "vm4kVlanGroup": vm4kVlanGroup,
       "vmVoiceVlanGroup": vmVoiceVlanGroup,
       "vm1kVlanGroup": vm1kVlanGroup,
       "vmMembershipGroup3": vmMembershipGroup3,
       "vmVoiceVlanExtGroup": vmVoiceVlanExtGroup,
       "vmMembershipExtGroup": vmMembershipExtGroup,
       "vmVlanCreationGroup": vmVlanCreationGroup}
)
