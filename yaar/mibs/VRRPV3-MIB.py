# SNMP MIB module (VRRPV3-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\VRRPV3-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:40:15 2026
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

(ifIndex,) = mibBuilder.importSymbols(
    "IF-MIB",
    "ifIndex")

(InetAddress,
 InetAddressType) = mibBuilder.importSymbols(
    "INET-ADDRESS-MIB",
    "InetAddress",
    "InetAddressType")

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
 iso,
 mib_2) = mibBuilder.importSymbols(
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
    "iso",
    "mib-2")

(DisplayString,
 MacAddress,
 PhysAddress,
 RowStatus,
 TextualConvention,
 TimeInterval,
 TimeStamp,
 TruthValue) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "MacAddress",
    "PhysAddress",
    "RowStatus",
    "TextualConvention",
    "TimeInterval",
    "TimeStamp",
    "TruthValue")


# MODULE-IDENTITY

vrrpv3MIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 207)
)
if mibBuilder.loadTexts:
    vrrpv3MIB.setRevisions(
        ("2012-02-12 00:00",)
    )
if mibBuilder.loadTexts:
    vrrpv3MIB.setLastUpdated("201202130000Z")
if mibBuilder.loadTexts:
    vrrpv3MIB.setOrganization("IETF VRRP Working Group")
if mibBuilder.loadTexts:
    vrrpv3MIB.setContactInfo("WG E-Mail: vrrp@ietf.org Editor: Kalyan Tata Nokia 313 Fairchild Dr, Mountain View, CA 94043 Tata_kalyan@yahoo.com")
if mibBuilder.loadTexts:
    vrrpv3MIB.setDescription("This MIB describes objects used for managing Virtual Router Redundancy Protocol version 3 (VRRPv3). Copyright (c) 2012 IETF Trust and the persons identified as authors of the code. All rights reserved. Redistribution and use in source and binary forms, with or without modification, is permitted pursuant to, and subject to the license terms contained in, the Simplified BSD License set forth in Section 4.c of the IETF Trust's Legal Provisions Relating to IETF Documents (http://trustee.ietf.org/license-info). This version of the MIB module is part of RFC 6527. Please see the RFC for full legal notices.")


# Types definitions


# TEXTUAL-CONVENTIONS



class Vrrpv3VrIdTC(TextualConvention, Integer32):
    status = "current"
    displayHint = "d"
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 255),
    )

    if mibBuilder.loadTexts:
        description = "The value of the Virtual Router Identifier noted as (VRID) in RFC 5798. This, along with interface index (ifIndex) and IP version, serves to uniquely identify a virtual router on a given VRRP router."
    if mibBuilder.loadTexts:
        reference = "RFC 5798 (Sections 3 and 5.2.3)"


# MIB Managed Objects in the order of their OIDs

_Vrrpv3Notifications_ObjectIdentity = ObjectIdentity
vrrpv3Notifications = _Vrrpv3Notifications_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 0)
)
_Vrrpv3Objects_ObjectIdentity = ObjectIdentity
vrrpv3Objects = _Vrrpv3Objects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 1)
)
_Vrrpv3Operations_ObjectIdentity = ObjectIdentity
vrrpv3Operations = _Vrrpv3Operations_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 1, 1)
)
_Vrrpv3OperationsTable_Object = MibTable
vrrpv3OperationsTable = _Vrrpv3OperationsTable_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1)
)
if mibBuilder.loadTexts:
    vrrpv3OperationsTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsTable.setDescription("Unified Operations table for a VRRP router that consists of a sequence (i.e., one or more conceptual rows) of 'vrrpv3OperationsEntry' items each of which describe the operational characteristics of a virtual router.")
_Vrrpv3OperationsEntry_Object = MibTableRow
vrrpv3OperationsEntry = _Vrrpv3OperationsEntry_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1)
)
vrrpv3OperationsEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "VRRPV3-MIB", "vrrpv3OperationsVrId"),
    (0, "VRRPV3-MIB", "vrrpv3OperationsInetAddrType"),
)
if mibBuilder.loadTexts:
    vrrpv3OperationsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsEntry.setDescription("An entry in the vrrpv3OperationsTable containing the operational characteristics of a virtual router. On a VRRP router, a given virtual router is identified by a combination of ifIndex, VRID, and the IP version. ifIndex represents an interface of the router. A row must be created with vrrpv3OperationsStatus set to initialize(1) and cannot transition to backup(2) or master(3) until vrrpv3OperationsRowStatus is transitioned to active(1). The information in this table is persistent and when written the entity SHOULD save the change to non- volatile storage.")
_Vrrpv3OperationsVrId_Type = Vrrpv3VrIdTC
_Vrrpv3OperationsVrId_Object = MibTableColumn
vrrpv3OperationsVrId = _Vrrpv3OperationsVrId_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 1),
    _Vrrpv3OperationsVrId_Type()
)
vrrpv3OperationsVrId.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vrrpv3OperationsVrId.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsVrId.setReference("RFC 4001")
if mibBuilder.loadTexts:
    vrrpv3OperationsVrId.setDescription("This object contains the Virtual Router Identifier (VRID).")
_Vrrpv3OperationsInetAddrType_Type = InetAddressType
_Vrrpv3OperationsInetAddrType_Object = MibTableColumn
vrrpv3OperationsInetAddrType = _Vrrpv3OperationsInetAddrType_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 2),
    _Vrrpv3OperationsInetAddrType_Type()
)
vrrpv3OperationsInetAddrType.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vrrpv3OperationsInetAddrType.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsInetAddrType.setReference("RFC 4001")
if mibBuilder.loadTexts:
    vrrpv3OperationsInetAddrType.setDescription("The IP address type of Vrrpv3OperationsEntry and Vrrpv3AssociatedIpAddrEntry. This value determines the type for vrrpv3OperationsMasterIpAddr, vrrpv3OperationsPrimaryIpAddr, and vrrpv3AssociatedIpAddrAddress. ipv4(1) and ipv6(2) are the only two values supported in this MIB module.")
_Vrrpv3OperationsMasterIpAddr_Type = InetAddress
_Vrrpv3OperationsMasterIpAddr_Object = MibTableColumn
vrrpv3OperationsMasterIpAddr = _Vrrpv3OperationsMasterIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 3),
    _Vrrpv3OperationsMasterIpAddr_Type()
)
vrrpv3OperationsMasterIpAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3OperationsMasterIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsMasterIpAddr.setReference("RFC 5798")
if mibBuilder.loadTexts:
    vrrpv3OperationsMasterIpAddr.setDescription("The master router's real IP address. The master router would set this address to vrrpv3OperationsPrimaryIpAddr while transitioning to master state. For backup routers, this is the IP address listed as the source in the VRRP advertisement last received by this virtual router.")
_Vrrpv3OperationsPrimaryIpAddr_Type = InetAddress
_Vrrpv3OperationsPrimaryIpAddr_Object = MibTableColumn
vrrpv3OperationsPrimaryIpAddr = _Vrrpv3OperationsPrimaryIpAddr_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 4),
    _Vrrpv3OperationsPrimaryIpAddr_Type()
)
vrrpv3OperationsPrimaryIpAddr.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsPrimaryIpAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsPrimaryIpAddr.setDescription("In the case where there is more than one IP Address (associated IP addresses) for a given 'ifIndex', this object is used to specify the IP address that will become the vrrpv3OperationsMasterIpAddr', should the virtual router transition from backup state to master.")
_Vrrpv3OperationsVirtualMacAddr_Type = MacAddress
_Vrrpv3OperationsVirtualMacAddr_Object = MibTableColumn
vrrpv3OperationsVirtualMacAddr = _Vrrpv3OperationsVirtualMacAddr_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 5),
    _Vrrpv3OperationsVirtualMacAddr_Type()
)
vrrpv3OperationsVirtualMacAddr.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3OperationsVirtualMacAddr.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsVirtualMacAddr.setDescription("The virtual MAC address of the virtual router. Although this object can be derived from the 'vrrpv3OperationsVrId' object, it is defined so that it is easily obtainable by a management application and can be included in VRRP-related SNMP notifications.")


class _Vrrpv3OperationsStatus_Type(Integer32):
    """Custom type vrrpv3OperationsStatus based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("initialize", 1),
          ("backup", 2),
          ("master", 3))
    )


_Vrrpv3OperationsStatus_Type.__name__ = "Integer32"
_Vrrpv3OperationsStatus_Object = MibTableColumn
vrrpv3OperationsStatus = _Vrrpv3OperationsStatus_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 6),
    _Vrrpv3OperationsStatus_Type()
)
vrrpv3OperationsStatus.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3OperationsStatus.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsStatus.setReference("RFC 5798")
if mibBuilder.loadTexts:
    vrrpv3OperationsStatus.setDescription("The current state of the virtual router. This object has three defined values: - 'initialize', which indicates that the virtual router is waiting for a startup event. - 'backup', which indicates that the virtual router is monitoring the availability of the master router. - 'master', which indicates that the virtual router is forwarding packets for IP addresses that are associated with this router.")


class _Vrrpv3OperationsPriority_Type(Unsigned32):
    """Custom type vrrpv3OperationsPriority based on Unsigned32"""
    defaultValue = 100

    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_Vrrpv3OperationsPriority_Type.__name__ = "Unsigned32"
_Vrrpv3OperationsPriority_Object = MibTableColumn
vrrpv3OperationsPriority = _Vrrpv3OperationsPriority_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 7),
    _Vrrpv3OperationsPriority_Type()
)
vrrpv3OperationsPriority.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsPriority.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsPriority.setReference("RFC 5798, Section 6.1")
if mibBuilder.loadTexts:
    vrrpv3OperationsPriority.setDescription("This object specifies the priority to be used for the virtual router master election process; higher values imply higher priority. A priority of '0', although not settable, is sent by the master router to indicate that this router has ceased to participate in VRRP, and a backup virtual router should transition to become a new master. A priority of 255 is used for the router that owns the associated IP address(es) for VRRP over IPv4 and hence is not settable. Setting the values of this object to 0 or 255 should be rejected by the agents implementing this MIB module. For example, an SNMP agent would return 'badValue(3)' when a user tries to set the values 0 or 255 for this object.")


class _Vrrpv3OperationsAddrCount_Type(Integer32):
    """Custom type vrrpv3OperationsAddrCount based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 255),
    )


_Vrrpv3OperationsAddrCount_Type.__name__ = "Integer32"
_Vrrpv3OperationsAddrCount_Object = MibTableColumn
vrrpv3OperationsAddrCount = _Vrrpv3OperationsAddrCount_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 8),
    _Vrrpv3OperationsAddrCount_Type()
)
vrrpv3OperationsAddrCount.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3OperationsAddrCount.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsAddrCount.setReference("RFC 5798, Section 6.1")
if mibBuilder.loadTexts:
    vrrpv3OperationsAddrCount.setDescription("The number of IP addresses that are associated with this virtual router. This number is equal to the number of rows in the vrrpv3AssociatedAddrTable that correspond to a given ifIndex/VRID/IP version.")


class _Vrrpv3OperationsAdvInterval_Type(TimeInterval):
    """Custom type vrrpv3OperationsAdvInterval based on TimeInterval"""
    defaultValue = 100

    subtypeSpec = TimeInterval.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(1, 4095),
    )


_Vrrpv3OperationsAdvInterval_Type.__name__ = "TimeInterval"
_Vrrpv3OperationsAdvInterval_Object = MibTableColumn
vrrpv3OperationsAdvInterval = _Vrrpv3OperationsAdvInterval_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 9),
    _Vrrpv3OperationsAdvInterval_Type()
)
vrrpv3OperationsAdvInterval.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsAdvInterval.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsAdvInterval.setUnits("centiseconds")
if mibBuilder.loadTexts:
    vrrpv3OperationsAdvInterval.setReference("RFC 5798, Section 6.1")
if mibBuilder.loadTexts:
    vrrpv3OperationsAdvInterval.setDescription("The time interval, in centiseconds, between sending advertisement messages. Only the master router sends VRRP advertisements.")


class _Vrrpv3OperationsPreemptMode_Type(TruthValue):
    """Custom type vrrpv3OperationsPreemptMode based on TruthValue"""
    defaultValue = 1


_Vrrpv3OperationsPreemptMode_Type.__name__ = "TruthValue"
_Vrrpv3OperationsPreemptMode_Object = MibTableColumn
vrrpv3OperationsPreemptMode = _Vrrpv3OperationsPreemptMode_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 10),
    _Vrrpv3OperationsPreemptMode_Type()
)
vrrpv3OperationsPreemptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsPreemptMode.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsPreemptMode.setReference("RFC 5798, Section 6.1")
if mibBuilder.loadTexts:
    vrrpv3OperationsPreemptMode.setDescription("Controls whether a higher priority virtual router will preempt a lower priority master.")


class _Vrrpv3OperationsAcceptMode_Type(TruthValue):
    """Custom type vrrpv3OperationsAcceptMode based on TruthValue"""
    defaultValue = 2


_Vrrpv3OperationsAcceptMode_Type.__name__ = "TruthValue"
_Vrrpv3OperationsAcceptMode_Object = MibTableColumn
vrrpv3OperationsAcceptMode = _Vrrpv3OperationsAcceptMode_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 11),
    _Vrrpv3OperationsAcceptMode_Type()
)
vrrpv3OperationsAcceptMode.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsAcceptMode.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsAcceptMode.setDescription("Controls whether a virtual router in master state will accept packets addressed to the address owner's IPv6 address as its own if it is not the IPv6 address owner. Default is false(2). This object is not relevant for rows representing VRRP over IPv4 and should be set to false(2).")
_Vrrpv3OperationsUpTime_Type = TimeTicks
_Vrrpv3OperationsUpTime_Object = MibTableColumn
vrrpv3OperationsUpTime = _Vrrpv3OperationsUpTime_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 12),
    _Vrrpv3OperationsUpTime_Type()
)
vrrpv3OperationsUpTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3OperationsUpTime.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsUpTime.setReference("RFC 5798, Section 6.1")
if mibBuilder.loadTexts:
    vrrpv3OperationsUpTime.setDescription("This value represents the amount of time, in TimeTicks (hundredth of a second), since this virtual router (i.e., the 'vrrpv3OperationsStatus') transitioned out of 'initialize'.")
_Vrrpv3OperationsRowStatus_Type = RowStatus
_Vrrpv3OperationsRowStatus_Object = MibTableColumn
vrrpv3OperationsRowStatus = _Vrrpv3OperationsRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 1, 1, 13),
    _Vrrpv3OperationsRowStatus_Type()
)
vrrpv3OperationsRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3OperationsRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsRowStatus.setDescription("The RowStatus variable should be used in accordance to installation and removal conventions for conceptual rows. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Until instances of all corresponding columns are appropriately configured, the value of the corresponding instance of the 'vrrpv3OperationsRowStatus' column will be read as notReady(3). In particular, a newly created row cannot be made active(1) until (minimally) the corresponding instance of vrrpv3OperationsInetAddrType, vrrpv3OperationsVrId, and vrrpv3OperationsPrimaryIpAddr has been set, and there is at least one active row in the 'vrrpv3AssociatedIpAddrTable' defining an associated IP address. notInService(2) should be used to administratively bring the row down. A typical order of operation to add a row is: 1. Create a row in vrrpv3OperationsTable with createAndWait(5). 2. Create one or more corresponding rows in vrrpv3AssociatedIpAddrTable. 3. Populate the vrrpv3OperationsEntry. 4. Set vrrpv3OperationsRowStatus to active(1). A typical order of operation to delete an entry is: 1. Set vrrpv3OperationsRowStatus to notInService(2). 2. Set the corresponding rows in vrrpv3AssociatedIpAddrTable to destroy(6) to delete the entry. 3. Set vrrpv3OperationsRowStatus to destroy(6) to delete the entry.")
_Vrrpv3AssociatedIpAddrTable_Object = MibTable
vrrpv3AssociatedIpAddrTable = _Vrrpv3AssociatedIpAddrTable_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 2)
)
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrTable.setDescription("The table of addresses associated with each virtual router.")
_Vrrpv3AssociatedIpAddrEntry_Object = MibTableRow
vrrpv3AssociatedIpAddrEntry = _Vrrpv3AssociatedIpAddrEntry_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 2, 1)
)
vrrpv3AssociatedIpAddrEntry.setIndexNames(
    (0, "IF-MIB", "ifIndex"),
    (0, "VRRPV3-MIB", "vrrpv3OperationsVrId"),
    (0, "VRRPV3-MIB", "vrrpv3OperationsInetAddrType"),
    (0, "VRRPV3-MIB", "vrrpv3AssociatedIpAddrAddress"),
)
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrEntry.setDescription("An entry in the table contains an IP address that is associated with a virtual router. The number of rows for a given IP version, VrID, and ifIndex will equal the number of IP addresses associated (e.g., backed up) by the virtual router (equivalent to 'vrrpv3OperationsIpAddrCount'). Rows in the table cannot be modified unless the value of 'vrrpv3OperationsStatus' for the corresponding entry in the vrrpv3OperationsTable has transitioned to initialize(1). The information in this table is persistent and when written the entity SHOULD save the change to non- volatile storage.")


class _Vrrpv3AssociatedIpAddrAddress_Type(InetAddress):
    """Custom type vrrpv3AssociatedIpAddrAddress based on InetAddress"""
    subtypeSpec = InetAddress.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueSizeConstraint(0, 0),
        ValueSizeConstraint(4, 4),
        ValueSizeConstraint(16, 16),
    )


_Vrrpv3AssociatedIpAddrAddress_Type.__name__ = "InetAddress"
_Vrrpv3AssociatedIpAddrAddress_Object = MibTableColumn
vrrpv3AssociatedIpAddrAddress = _Vrrpv3AssociatedIpAddrAddress_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 2, 1, 1),
    _Vrrpv3AssociatedIpAddrAddress_Type()
)
vrrpv3AssociatedIpAddrAddress.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrAddress.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrAddress.setReference("RFC 5798")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrAddress.setDescription("The assigned IP addresses that a virtual router is responsible for backing up. The IP address type is determined by the value of vrrpv3OperationsInetAddrType in the index of this row.")
_Vrrpv3AssociatedIpAddrRowStatus_Type = RowStatus
_Vrrpv3AssociatedIpAddrRowStatus_Object = MibTableColumn
vrrpv3AssociatedIpAddrRowStatus = _Vrrpv3AssociatedIpAddrRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 1, 2, 1, 2),
    _Vrrpv3AssociatedIpAddrRowStatus_Type()
)
vrrpv3AssociatedIpAddrRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3AssociatedIpAddrRowStatus.setDescription("The row status variable, used according to installation and removal conventions for conceptual rows. To create a row in this table, a manager sets this object to either createAndGo(4) or createAndWait(5). Setting this object to active(1) results in the addition of an associated address for a virtual router. Setting this object to notInService(2) results in administratively bringing down the row. Destroying the entry or setting it to destroy(6) removes the associated address from the virtual router. The use of other values is implementation-dependent. Implementations should not allow deletion of the last row corresponding to an active row in vrrpv3OperationsTable. Refer to the description of vrrpv3OperationsRowStatus for typical row creation and deletion scenarios.")
_Vrrpv3Statistics_ObjectIdentity = ObjectIdentity
vrrpv3Statistics = _Vrrpv3Statistics_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 1, 2)
)
_Vrrpv3RouterChecksumErrors_Type = Counter64
_Vrrpv3RouterChecksumErrors_Object = MibScalar
vrrpv3RouterChecksumErrors = _Vrrpv3RouterChecksumErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 1),
    _Vrrpv3RouterChecksumErrors_Type()
)
vrrpv3RouterChecksumErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3RouterChecksumErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3RouterChecksumErrors.setReference("RFC 5798, Section 5.2.8")
if mibBuilder.loadTexts:
    vrrpv3RouterChecksumErrors.setDescription("The total number of VRRP packets received with an invalid VRRP checksum value. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3GlobalStatisticsDiscontinuityTime.")
_Vrrpv3RouterVersionErrors_Type = Counter64
_Vrrpv3RouterVersionErrors_Object = MibScalar
vrrpv3RouterVersionErrors = _Vrrpv3RouterVersionErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 2),
    _Vrrpv3RouterVersionErrors_Type()
)
vrrpv3RouterVersionErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3RouterVersionErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3RouterVersionErrors.setReference("RFC 5798, Section 5.2.1")
if mibBuilder.loadTexts:
    vrrpv3RouterVersionErrors.setDescription("The total number of VRRP packets received with an unknown or unsupported version number. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3GlobalStatisticsDiscontinuityTime.")
_Vrrpv3RouterVrIdErrors_Type = Counter64
_Vrrpv3RouterVrIdErrors_Object = MibScalar
vrrpv3RouterVrIdErrors = _Vrrpv3RouterVrIdErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 3),
    _Vrrpv3RouterVrIdErrors_Type()
)
vrrpv3RouterVrIdErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3RouterVrIdErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3RouterVrIdErrors.setReference("RFC 5798, Section 5.2.3")
if mibBuilder.loadTexts:
    vrrpv3RouterVrIdErrors.setDescription("The total number of VRRP packets received with a VRID that is not valid for any virtual router on this router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3GlobalStatisticsDiscontinuityTime.")
_Vrrpv3GlobalStatisticsDiscontinuityTime_Type = TimeStamp
_Vrrpv3GlobalStatisticsDiscontinuityTime_Object = MibScalar
vrrpv3GlobalStatisticsDiscontinuityTime = _Vrrpv3GlobalStatisticsDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 4),
    _Vrrpv3GlobalStatisticsDiscontinuityTime_Type()
)
vrrpv3GlobalStatisticsDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3GlobalStatisticsDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3GlobalStatisticsDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which one of vrrpv3RouterChecksumErrors, vrrpv3RouterVersionErrors, and vrrpv3RouterVrIdErrors suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_Vrrpv3StatisticsTable_Object = MibTable
vrrpv3StatisticsTable = _Vrrpv3StatisticsTable_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5)
)
if mibBuilder.loadTexts:
    vrrpv3StatisticsTable.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsTable.setDescription("Table of virtual router statistics.")
_Vrrpv3StatisticsEntry_Object = MibTableRow
vrrpv3StatisticsEntry = _Vrrpv3StatisticsEntry_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1)
)
if mibBuilder.loadTexts:
    vrrpv3StatisticsEntry.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsEntry.setDescription("An entry in the table containing statistics information about a given virtual router.")
_Vrrpv3StatisticsMasterTransitions_Type = Counter32
_Vrrpv3StatisticsMasterTransitions_Object = MibTableColumn
vrrpv3StatisticsMasterTransitions = _Vrrpv3StatisticsMasterTransitions_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 1),
    _Vrrpv3StatisticsMasterTransitions_Type()
)
vrrpv3StatisticsMasterTransitions.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsMasterTransitions.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsMasterTransitions.setDescription("The total number of times that this virtual router's state has transitioned to master state. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")


class _Vrrpv3StatisticsNewMasterReason_Type(Integer32):
    """Custom type vrrpv3StatisticsNewMasterReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3)
        )
    )
    namedValues = NamedValues(
        *(("notMaster", 0),
          ("priority", 1),
          ("preempted", 2),
          ("masterNoResponse", 3))
    )


_Vrrpv3StatisticsNewMasterReason_Type.__name__ = "Integer32"
_Vrrpv3StatisticsNewMasterReason_Object = MibTableColumn
vrrpv3StatisticsNewMasterReason = _Vrrpv3StatisticsNewMasterReason_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 2),
    _Vrrpv3StatisticsNewMasterReason_Type()
)
vrrpv3StatisticsNewMasterReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsNewMasterReason.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsNewMasterReason.setDescription("This indicates the reason for the virtual router to transition to master state. If the virtual router never transitioned to master state, the value of this object is notMaster(0). Otherwise, this indicates the reason this virtual router transitioned to master state the last time. Used by vrrpv3NewMaster notification.")
_Vrrpv3StatisticsRcvdAdvertisements_Type = Counter64
_Vrrpv3StatisticsRcvdAdvertisements_Object = MibTableColumn
vrrpv3StatisticsRcvdAdvertisements = _Vrrpv3StatisticsRcvdAdvertisements_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 3),
    _Vrrpv3StatisticsRcvdAdvertisements_Type()
)
vrrpv3StatisticsRcvdAdvertisements.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdAdvertisements.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdAdvertisements.setDescription("The total number of VRRP advertisements received by this virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsAdvIntervalErrors_Type = Counter64
_Vrrpv3StatisticsAdvIntervalErrors_Object = MibTableColumn
vrrpv3StatisticsAdvIntervalErrors = _Vrrpv3StatisticsAdvIntervalErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 4),
    _Vrrpv3StatisticsAdvIntervalErrors_Type()
)
vrrpv3StatisticsAdvIntervalErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsAdvIntervalErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsAdvIntervalErrors.setDescription("The total number of VRRP advertisement packets received for which the advertisement interval is different from the vrrpv3OperationsAdvInterval configured on this virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsIpTtlErrors_Type = Counter64
_Vrrpv3StatisticsIpTtlErrors_Object = MibTableColumn
vrrpv3StatisticsIpTtlErrors = _Vrrpv3StatisticsIpTtlErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 5),
    _Vrrpv3StatisticsIpTtlErrors_Type()
)
vrrpv3StatisticsIpTtlErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsIpTtlErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsIpTtlErrors.setReference("RFC 5798, Section 5.1.1.3")
if mibBuilder.loadTexts:
    vrrpv3StatisticsIpTtlErrors.setDescription("The total number of VRRP packets received by the virtual router with IPv4 TTL (for VRRP over IPv4) or IPv6 Hop Limit (for VRRP over IPv6) not equal to 255. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")


class _Vrrpv3StatisticsProtoErrReason_Type(Integer32):
    """Custom type vrrpv3StatisticsProtoErrReason based on Integer32"""
    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(0,
              1,
              2,
              3,
              4)
        )
    )
    namedValues = NamedValues(
        *(("noError", 0),
          ("ipTtlError", 1),
          ("versionError", 2),
          ("checksumError", 3),
          ("vrIdError", 4))
    )


_Vrrpv3StatisticsProtoErrReason_Type.__name__ = "Integer32"
_Vrrpv3StatisticsProtoErrReason_Object = MibTableColumn
vrrpv3StatisticsProtoErrReason = _Vrrpv3StatisticsProtoErrReason_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 6),
    _Vrrpv3StatisticsProtoErrReason_Type()
)
vrrpv3StatisticsProtoErrReason.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsProtoErrReason.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsProtoErrReason.setDescription("This indicates the reason for the last protocol error. This SHOULD be set to noError(0) when no protocol errors are encountered. Used by vrrpv3ProtoError notification.")
_Vrrpv3StatisticsRcvdPriZeroPackets_Type = Counter64
_Vrrpv3StatisticsRcvdPriZeroPackets_Object = MibTableColumn
vrrpv3StatisticsRcvdPriZeroPackets = _Vrrpv3StatisticsRcvdPriZeroPackets_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 7),
    _Vrrpv3StatisticsRcvdPriZeroPackets_Type()
)
vrrpv3StatisticsRcvdPriZeroPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdPriZeroPackets.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdPriZeroPackets.setReference("RFC 5798, Section 5.2.4")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdPriZeroPackets.setDescription("The total number of VRRP packets received by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsSentPriZeroPackets_Type = Counter64
_Vrrpv3StatisticsSentPriZeroPackets_Object = MibTableColumn
vrrpv3StatisticsSentPriZeroPackets = _Vrrpv3StatisticsSentPriZeroPackets_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 8),
    _Vrrpv3StatisticsSentPriZeroPackets_Type()
)
vrrpv3StatisticsSentPriZeroPackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsSentPriZeroPackets.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsSentPriZeroPackets.setReference("RFC 5798, Section 5.2.4")
if mibBuilder.loadTexts:
    vrrpv3StatisticsSentPriZeroPackets.setDescription("The total number of VRRP packets sent by the virtual router with a priority of '0'. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsRcvdInvalidTypePackets_Type = Counter64
_Vrrpv3StatisticsRcvdInvalidTypePackets_Object = MibTableColumn
vrrpv3StatisticsRcvdInvalidTypePackets = _Vrrpv3StatisticsRcvdInvalidTypePackets_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 9),
    _Vrrpv3StatisticsRcvdInvalidTypePackets_Type()
)
vrrpv3StatisticsRcvdInvalidTypePackets.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdInvalidTypePackets.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRcvdInvalidTypePackets.setDescription("The number of VRRP packets received by the virtual router with an invalid value in the 'type' field. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsAddressListErrors_Type = Counter64
_Vrrpv3StatisticsAddressListErrors_Object = MibTableColumn
vrrpv3StatisticsAddressListErrors = _Vrrpv3StatisticsAddressListErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 10),
    _Vrrpv3StatisticsAddressListErrors_Type()
)
vrrpv3StatisticsAddressListErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsAddressListErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsAddressListErrors.setDescription("The total number of packets received for which the address list does not match the locally configured list for the virtual router. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsPacketLengthErrors_Type = Counter64
_Vrrpv3StatisticsPacketLengthErrors_Object = MibTableColumn
vrrpv3StatisticsPacketLengthErrors = _Vrrpv3StatisticsPacketLengthErrors_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 11),
    _Vrrpv3StatisticsPacketLengthErrors_Type()
)
vrrpv3StatisticsPacketLengthErrors.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsPacketLengthErrors.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsPacketLengthErrors.setDescription("The total number of packets received with a packet length less than the length of the VRRP header. Discontinuities in the value of this counter can occur at re-initialization of the management system, and at other times as indicated by the value of vrrpv3StatisticsRowDiscontinuityTime.")
_Vrrpv3StatisticsRowDiscontinuityTime_Type = TimeStamp
_Vrrpv3StatisticsRowDiscontinuityTime_Object = MibTableColumn
vrrpv3StatisticsRowDiscontinuityTime = _Vrrpv3StatisticsRowDiscontinuityTime_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 12),
    _Vrrpv3StatisticsRowDiscontinuityTime_Type()
)
vrrpv3StatisticsRowDiscontinuityTime.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRowDiscontinuityTime.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRowDiscontinuityTime.setDescription("The value of sysUpTime on the most recent occasion at which any one or more of this entry's counters suffered a discontinuity. If no such discontinuities have occurred since the last re-initialization of the local management subsystem, then this object contains a zero value.")
_Vrrpv3StatisticsRefreshRate_Type = Unsigned32
_Vrrpv3StatisticsRefreshRate_Object = MibTableColumn
vrrpv3StatisticsRefreshRate = _Vrrpv3StatisticsRefreshRate_Object(
    (1, 3, 6, 1, 2, 1, 207, 1, 2, 5, 1, 13),
    _Vrrpv3StatisticsRefreshRate_Type()
)
vrrpv3StatisticsRefreshRate.setMaxAccess("read-only")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRefreshRate.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRefreshRate.setUnits("milliseconds")
if mibBuilder.loadTexts:
    vrrpv3StatisticsRefreshRate.setDescription("The minimum reasonable polling interval for this entry. This object provides an indication of the minimum amount of time required to update the counters in this entry.")
_Vrrpv3Conformance_ObjectIdentity = ObjectIdentity
vrrpv3Conformance = _Vrrpv3Conformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 2)
)
_Vrrpv3Compliances_ObjectIdentity = ObjectIdentity
vrrpv3Compliances = _Vrrpv3Compliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 2, 1)
)
_Vrrpv3Groups_ObjectIdentity = ObjectIdentity
vrrpv3Groups = _Vrrpv3Groups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 207, 2, 2)
)
vrrpv3OperationsEntry.registerAugmentions(
    ("VRRPV3-MIB",
     "vrrpv3StatisticsEntry")
)
vrrpv3StatisticsEntry.setIndexNames(*vrrpv3OperationsEntry.getIndexNames())

# Managed Objects groups

vrrpv3OperationsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 207, 2, 2, 1)
)
vrrpv3OperationsGroup.setObjects(
      *(("VRRPV3-MIB", "vrrpv3OperationsVirtualMacAddr"),
        ("VRRPV3-MIB", "vrrpv3OperationsStatus"),
        ("VRRPV3-MIB", "vrrpv3OperationsPriority"),
        ("VRRPV3-MIB", "vrrpv3OperationsMasterIpAddr"),
        ("VRRPV3-MIB", "vrrpv3OperationsAdvInterval"),
        ("VRRPV3-MIB", "vrrpv3OperationsPreemptMode"),
        ("VRRPV3-MIB", "vrrpv3OperationsAcceptMode"),
        ("VRRPV3-MIB", "vrrpv3OperationsUpTime"),
        ("VRRPV3-MIB", "vrrpv3OperationsRowStatus"),
        ("VRRPV3-MIB", "vrrpv3OperationsAddrCount"),
        ("VRRPV3-MIB", "vrrpv3OperationsPrimaryIpAddr"),
        ("VRRPV3-MIB", "vrrpv3AssociatedIpAddrRowStatus"))
)
if mibBuilder.loadTexts:
    vrrpv3OperationsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3OperationsGroup.setDescription("Conformance group for VRRPv3 operations.")

vrrpv3StatisticsGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 207, 2, 2, 2)
)
vrrpv3StatisticsGroup.setObjects(
      *(("VRRPV3-MIB", "vrrpv3RouterChecksumErrors"),
        ("VRRPV3-MIB", "vrrpv3RouterVersionErrors"),
        ("VRRPV3-MIB", "vrrpv3RouterVrIdErrors"),
        ("VRRPV3-MIB", "vrrpv3StatisticsMasterTransitions"),
        ("VRRPV3-MIB", "vrrpv3StatisticsNewMasterReason"),
        ("VRRPV3-MIB", "vrrpv3StatisticsRcvdAdvertisements"),
        ("VRRPV3-MIB", "vrrpv3StatisticsAdvIntervalErrors"),
        ("VRRPV3-MIB", "vrrpv3StatisticsRcvdPriZeroPackets"),
        ("VRRPV3-MIB", "vrrpv3StatisticsSentPriZeroPackets"),
        ("VRRPV3-MIB", "vrrpv3StatisticsRcvdInvalidTypePackets"),
        ("VRRPV3-MIB", "vrrpv3StatisticsIpTtlErrors"),
        ("VRRPV3-MIB", "vrrpv3StatisticsProtoErrReason"),
        ("VRRPV3-MIB", "vrrpv3StatisticsAddressListErrors"),
        ("VRRPV3-MIB", "vrrpv3StatisticsPacketLengthErrors"),
        ("VRRPV3-MIB", "vrrpv3StatisticsRowDiscontinuityTime"),
        ("VRRPV3-MIB", "vrrpv3StatisticsRefreshRate"))
)
if mibBuilder.loadTexts:
    vrrpv3StatisticsGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsGroup.setDescription("Conformance group for VRRPv3 statistics.")

vrrpv3StatisticsDiscontinuityGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 207, 2, 2, 3)
)
vrrpv3StatisticsDiscontinuityGroup.setObjects(
    ("VRRPV3-MIB", "vrrpv3GlobalStatisticsDiscontinuityTime")
)
if mibBuilder.loadTexts:
    vrrpv3StatisticsDiscontinuityGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3StatisticsDiscontinuityGroup.setDescription("Objects providing information about counter discontinuities.")

vrrpv3InfoGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 207, 2, 2, 4)
)
vrrpv3InfoGroup.setObjects(
      *(("VRRPV3-MIB", "vrrpv3StatisticsProtoErrReason"),
        ("VRRPV3-MIB", "vrrpv3StatisticsNewMasterReason"))
)
if mibBuilder.loadTexts:
    vrrpv3InfoGroup.setStatus("current")
if mibBuilder.loadTexts:
    vrrpv3InfoGroup.setDescription("Conformance group for objects contained in VRRPv3 notifications.")


# Notification objects

vrrpv3NewMaster = NotificationType(
    (1, 3, 6, 1, 2, 1, 207, 0, 1)
)
vrrpv3NewMaster.setObjects(
      *(("VRRPV3-MIB", "vrrpv3OperationsMasterIpAddr"),
        ("VRRPV3-MIB", "vrrpv3StatisticsNewMasterReason"))
)
if mibBuilder.loadTexts:
    vrrpv3NewMaster.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpv3NewMaster.setDescription("The newMaster notification indicates that the sending agent has transitioned to master state.")

vrrpv3ProtoError = NotificationType(
    (1, 3, 6, 1, 2, 1, 207, 0, 2)
)
vrrpv3ProtoError.setObjects(
    ("VRRPV3-MIB", "vrrpv3StatisticsProtoErrReason")
)
if mibBuilder.loadTexts:
    vrrpv3ProtoError.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpv3ProtoError.setDescription("The notification indicates that the sending agent has encountered the protocol error indicated by vrrpv3StatisticsProtoErrReason.")


# Notifications groups

vrrpv3NotificationsGroup = NotificationGroup(
    (1, 3, 6, 1, 2, 1, 207, 2, 2, 5)
)
vrrpv3NotificationsGroup.setObjects(
      *(("VRRPV3-MIB", "vrrpv3NewMaster"),
        ("VRRPV3-MIB", "vrrpv3ProtoError"))
)
if mibBuilder.loadTexts:
    vrrpv3NotificationsGroup.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpv3NotificationsGroup.setDescription("The VRRP MIB Notification Group.")


# Agent capabilities


# Module compliance

vrrpv3FullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 207, 2, 1, 1)
)
vrrpv3FullCompliance.setObjects(
      *(("VRRPV3-MIB", "vrrpv3OperationsGroup"),
        ("VRRPV3-MIB", "vrrpv3StatisticsGroup"),
        ("VRRPV3-MIB", "vrrpv3InfoGroup"),
        ("VRRPV3-MIB", "vrrpv3NotificationsGroup"))
)
if mibBuilder.loadTexts:
    vrrpv3FullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpv3FullCompliance.setDescription("The compliance statement")

vrrpv3ReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 207, 2, 1, 2)
)
vrrpv3ReadOnlyCompliance.setObjects(
      *(("VRRPV3-MIB", "vrrpv3OperationsGroup"),
        ("VRRPV3-MIB", "vrrpv3StatisticsGroup"),
        ("VRRPV3-MIB", "vrrpv3StatisticsDiscontinuityGroup"),
        ("VRRPV3-MIB", "vrrpv3InfoGroup"),
        ("VRRPV3-MIB", "vrrpv3NotificationsGroup"))
)
if mibBuilder.loadTexts:
    vrrpv3ReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    vrrpv3ReadOnlyCompliance.setDescription("When this MIB module is implemented without support for read-create (i.e., in read-only mode), then such an implementation can claim read-only compliance. Such a device can then be monitored, but cannot be configured with this MIB.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "VRRPV3-MIB",
    **{"Vrrpv3VrIdTC": Vrrpv3VrIdTC,
       "vrrpv3MIB": vrrpv3MIB,
       "vrrpv3Notifications": vrrpv3Notifications,
       "vrrpv3NewMaster": vrrpv3NewMaster,
       "vrrpv3ProtoError": vrrpv3ProtoError,
       "vrrpv3Objects": vrrpv3Objects,
       "vrrpv3Operations": vrrpv3Operations,
       "vrrpv3OperationsTable": vrrpv3OperationsTable,
       "vrrpv3OperationsEntry": vrrpv3OperationsEntry,
       "vrrpv3OperationsVrId": vrrpv3OperationsVrId,
       "vrrpv3OperationsInetAddrType": vrrpv3OperationsInetAddrType,
       "vrrpv3OperationsMasterIpAddr": vrrpv3OperationsMasterIpAddr,
       "vrrpv3OperationsPrimaryIpAddr": vrrpv3OperationsPrimaryIpAddr,
       "vrrpv3OperationsVirtualMacAddr": vrrpv3OperationsVirtualMacAddr,
       "vrrpv3OperationsStatus": vrrpv3OperationsStatus,
       "vrrpv3OperationsPriority": vrrpv3OperationsPriority,
       "vrrpv3OperationsAddrCount": vrrpv3OperationsAddrCount,
       "vrrpv3OperationsAdvInterval": vrrpv3OperationsAdvInterval,
       "vrrpv3OperationsPreemptMode": vrrpv3OperationsPreemptMode,
       "vrrpv3OperationsAcceptMode": vrrpv3OperationsAcceptMode,
       "vrrpv3OperationsUpTime": vrrpv3OperationsUpTime,
       "vrrpv3OperationsRowStatus": vrrpv3OperationsRowStatus,
       "vrrpv3AssociatedIpAddrTable": vrrpv3AssociatedIpAddrTable,
       "vrrpv3AssociatedIpAddrEntry": vrrpv3AssociatedIpAddrEntry,
       "vrrpv3AssociatedIpAddrAddress": vrrpv3AssociatedIpAddrAddress,
       "vrrpv3AssociatedIpAddrRowStatus": vrrpv3AssociatedIpAddrRowStatus,
       "vrrpv3Statistics": vrrpv3Statistics,
       "vrrpv3RouterChecksumErrors": vrrpv3RouterChecksumErrors,
       "vrrpv3RouterVersionErrors": vrrpv3RouterVersionErrors,
       "vrrpv3RouterVrIdErrors": vrrpv3RouterVrIdErrors,
       "vrrpv3GlobalStatisticsDiscontinuityTime": vrrpv3GlobalStatisticsDiscontinuityTime,
       "vrrpv3StatisticsTable": vrrpv3StatisticsTable,
       "vrrpv3StatisticsEntry": vrrpv3StatisticsEntry,
       "vrrpv3StatisticsMasterTransitions": vrrpv3StatisticsMasterTransitions,
       "vrrpv3StatisticsNewMasterReason": vrrpv3StatisticsNewMasterReason,
       "vrrpv3StatisticsRcvdAdvertisements": vrrpv3StatisticsRcvdAdvertisements,
       "vrrpv3StatisticsAdvIntervalErrors": vrrpv3StatisticsAdvIntervalErrors,
       "vrrpv3StatisticsIpTtlErrors": vrrpv3StatisticsIpTtlErrors,
       "vrrpv3StatisticsProtoErrReason": vrrpv3StatisticsProtoErrReason,
       "vrrpv3StatisticsRcvdPriZeroPackets": vrrpv3StatisticsRcvdPriZeroPackets,
       "vrrpv3StatisticsSentPriZeroPackets": vrrpv3StatisticsSentPriZeroPackets,
       "vrrpv3StatisticsRcvdInvalidTypePackets": vrrpv3StatisticsRcvdInvalidTypePackets,
       "vrrpv3StatisticsAddressListErrors": vrrpv3StatisticsAddressListErrors,
       "vrrpv3StatisticsPacketLengthErrors": vrrpv3StatisticsPacketLengthErrors,
       "vrrpv3StatisticsRowDiscontinuityTime": vrrpv3StatisticsRowDiscontinuityTime,
       "vrrpv3StatisticsRefreshRate": vrrpv3StatisticsRefreshRate,
       "vrrpv3Conformance": vrrpv3Conformance,
       "vrrpv3Compliances": vrrpv3Compliances,
       "vrrpv3FullCompliance": vrrpv3FullCompliance,
       "vrrpv3ReadOnlyCompliance": vrrpv3ReadOnlyCompliance,
       "vrrpv3Groups": vrrpv3Groups,
       "vrrpv3OperationsGroup": vrrpv3OperationsGroup,
       "vrrpv3StatisticsGroup": vrrpv3StatisticsGroup,
       "vrrpv3StatisticsDiscontinuityGroup": vrrpv3StatisticsDiscontinuityGroup,
       "vrrpv3InfoGroup": vrrpv3InfoGroup,
       "vrrpv3NotificationsGroup": vrrpv3NotificationsGroup}
)
