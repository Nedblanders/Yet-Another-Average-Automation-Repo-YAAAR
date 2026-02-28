# SNMP MIB module (MPLS-LDP-GENERIC-STD-MIB) expressed in pysnmp data model.
#
# This Python module is designed to be imported and executed by the
# pysnmp library.
#
# See https://www.pysnmp.com/pysnmp for further information.
#
# Notes
# -----
# ASN.1 source file://C:\Users\carso\OneDrive\Documents\dev\yaar\mibs\MPLS-LDP-GENERIC-STD-MIB.my
# Produced by pysmi-1.6.2 at Wed Jan  7 19:35:03 2026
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

(InterfaceIndexOrZero,) = mibBuilder.importSymbols(
    "IF-MIB",
    "InterfaceIndexOrZero")

(mplsLdpEntityIndex,
 mplsLdpEntityLdpId) = mibBuilder.importSymbols(
    "MPLS-LDP-STD-MIB",
    "mplsLdpEntityIndex",
    "mplsLdpEntityLdpId")

(mplsStdMIB,) = mibBuilder.importSymbols(
    "MPLS-TC-STD-MIB",
    "mplsStdMIB")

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
 StorageType,
 TextualConvention) = mibBuilder.importSymbols(
    "SNMPv2-TC",
    "DisplayString",
    "PhysAddress",
    "RowStatus",
    "StorageType",
    "TextualConvention")


# MODULE-IDENTITY

mplsLdpGenericStdMIB = ModuleIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7)
)
if mibBuilder.loadTexts:
    mplsLdpGenericStdMIB.setRevisions(
        ("2004-06-03 00:00",)
    )
if mibBuilder.loadTexts:
    mplsLdpGenericStdMIB.setLastUpdated("200406030000Z")
if mibBuilder.loadTexts:
    mplsLdpGenericStdMIB.setOrganization("Multiprotocol Label Switching (mpls) Working Group")
if mibBuilder.loadTexts:
    mplsLdpGenericStdMIB.setContactInfo("Joan Cucchiara (jcucchiara@mindspring.com) Marconi Communications, Inc. Hans Sjostrand (hans@ipunplugged.com) ipUnplugged James V. Luciani (james_luciani@mindspring.com) Marconi Communications, Inc. Working Group Chairs: George Swallow, email: swallow@cisco.com Loa Andersson, email: loa@pi.se MPLS Working Group, email: mpls@uu.net ")
if mibBuilder.loadTexts:
    mplsLdpGenericStdMIB.setDescription("Copyright (C) The Internet Society (year). The initial version of this MIB module was published in RFC 3815. For full legal notices see the RFC itself or see: http://www.ietf.org/copyrights/ianamib.html This MIB contains managed object definitions for configuring and monitoring the Multiprotocol Label Switching (MPLS), Label Distribution Protocol (LDP), utilizing ethernet as the Layer 2 media.")


# Types definitions


# TEXTUAL-CONVENTIONS



# MIB Managed Objects in the order of their OIDs

_MplsLdpGenericObjects_ObjectIdentity = ObjectIdentity
mplsLdpGenericObjects = _MplsLdpGenericObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1)
)
_MplsLdpEntityGenericObjects_ObjectIdentity = ObjectIdentity
mplsLdpEntityGenericObjects = _MplsLdpEntityGenericObjects_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1)
)
_MplsLdpEntityGenericLRTable_Object = MibTable
mplsLdpEntityGenericLRTable = _MplsLdpEntityGenericLRTable_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1)
)
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRTable.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRTable.setDescription("The MPLS LDP Entity Generic Label Range (LR) Table. The purpose of this table is to provide a mechanism for configurating a contiguous range of generic labels, or a 'label range' for LDP Entities. LDP Entities which use Generic Labels must have at least one entry in this table. In other words, this table 'extends' the mpldLdpEntityTable for Generic Labels.")
_MplsLdpEntityGenericLREntry_Object = MibTableRow
mplsLdpEntityGenericLREntry = _MplsLdpEntityGenericLREntry_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1)
)
mplsLdpEntityGenericLREntry.setIndexNames(
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityLdpId"),
    (0, "MPLS-LDP-STD-MIB", "mplsLdpEntityIndex"),
    (0, "MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericLRMin"),
    (0, "MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericLRMax"),
)
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLREntry.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLREntry.setDescription("A row in the LDP Entity Generic Label Range (LR) Table. One entry in this table contains information on a single range of labels represented by the configured Upper and Lower Bounds pairs. NOTE: there is NO corresponding LDP message which relates to the information in this table, however, this table does provide a way for a user to 'reserve' a generic label range. NOTE: The ranges for a specific LDP Entity are UNIQUE and non-overlapping. A row will not be created unless a unique and non-overlapping range is specified.")


class _MplsLdpEntityGenericLRMin_Type(Unsigned32):
    """Custom type mplsLdpEntityGenericLRMin based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1048575),
    )


_MplsLdpEntityGenericLRMin_Type.__name__ = "Unsigned32"
_MplsLdpEntityGenericLRMin_Object = MibTableColumn
mplsLdpEntityGenericLRMin = _MplsLdpEntityGenericLRMin_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 1),
    _MplsLdpEntityGenericLRMin_Type()
)
mplsLdpEntityGenericLRMin.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRMin.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRMin.setDescription("The minimum label configured for this range.")


class _MplsLdpEntityGenericLRMax_Type(Unsigned32):
    """Custom type mplsLdpEntityGenericLRMax based on Unsigned32"""
    subtypeSpec = Unsigned32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        ValueRangeConstraint(0, 1048575),
    )


_MplsLdpEntityGenericLRMax_Type.__name__ = "Unsigned32"
_MplsLdpEntityGenericLRMax_Object = MibTableColumn
mplsLdpEntityGenericLRMax = _MplsLdpEntityGenericLRMax_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 2),
    _MplsLdpEntityGenericLRMax_Type()
)
mplsLdpEntityGenericLRMax.setMaxAccess("not-accessible")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRMax.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRMax.setDescription("The maximum label configured for this range.")


class _MplsLdpEntityGenericLabelSpace_Type(Integer32):
    """Custom type mplsLdpEntityGenericLabelSpace based on Integer32"""
    defaultValue = 1

    subtypeSpec = Integer32.subtypeSpec
    subtypeSpec += ConstraintsUnion(
        SingleValueConstraint(
            *(1,
              2)
        )
    )
    namedValues = NamedValues(
        *(("perPlatform", 1),
          ("perInterface", 2))
    )


_MplsLdpEntityGenericLabelSpace_Type.__name__ = "Integer32"
_MplsLdpEntityGenericLabelSpace_Object = MibTableColumn
mplsLdpEntityGenericLabelSpace = _MplsLdpEntityGenericLabelSpace_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 3),
    _MplsLdpEntityGenericLabelSpace_Type()
)
mplsLdpEntityGenericLabelSpace.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLabelSpace.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLabelSpace.setReference("RFC3036, LDP Specification, Section 2.2.1, Label Spaces.")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLabelSpace.setDescription("This value of this object is perPlatform(1), then this means that the label space type is per platform. If this object is perInterface(2), then this means that the label space type is per Interface.")
_MplsLdpEntityGenericIfIndexOrZero_Type = InterfaceIndexOrZero
_MplsLdpEntityGenericIfIndexOrZero_Object = MibTableColumn
mplsLdpEntityGenericIfIndexOrZero = _MplsLdpEntityGenericIfIndexOrZero_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 4),
    _MplsLdpEntityGenericIfIndexOrZero_Type()
)
mplsLdpEntityGenericIfIndexOrZero.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericIfIndexOrZero.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericIfIndexOrZero.setDescription("This value represents either the InterfaceIndex of the 'ifLayer' where these Generic Label would be created, or 0 (zero). The value of zero means that the InterfaceIndex is not known. However, if the InterfaceIndex is known, then it must be represented by this value. If an InterfaceIndex becomes known, then the network management entity (e.g., SNMP agent) responsible for this object MUST change the value from 0 (zero) to the value of the InterfaceIndex.")


class _MplsLdpEntityGenericLRStorageType_Type(StorageType):
    """Custom type mplsLdpEntityGenericLRStorageType based on StorageType"""
    defaultValue = 3


_MplsLdpEntityGenericLRStorageType_Type.__name__ = "StorageType"
_MplsLdpEntityGenericLRStorageType_Object = MibTableColumn
mplsLdpEntityGenericLRStorageType = _MplsLdpEntityGenericLRStorageType_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 5),
    _MplsLdpEntityGenericLRStorageType_Type()
)
mplsLdpEntityGenericLRStorageType.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRStorageType.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRStorageType.setDescription("The storage type for this conceptual row. Conceptual rows having the value 'permanent(4)' need not allow write-access to any columnar objects in the row.")
_MplsLdpEntityGenericLRRowStatus_Type = RowStatus
_MplsLdpEntityGenericLRRowStatus_Object = MibTableColumn
mplsLdpEntityGenericLRRowStatus = _MplsLdpEntityGenericLRRowStatus_Object(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 1, 1, 1, 1, 6),
    _MplsLdpEntityGenericLRRowStatus_Type()
)
mplsLdpEntityGenericLRRowStatus.setMaxAccess("read-create")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRRowStatus.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpEntityGenericLRRowStatus.setDescription("The status of this conceptual row. All writable objects in this row may be modified at any time, however, as described in detail in the section entitled, 'Changing Values After Session Establishment', and again described in the DESCRIPTION clause of the mplsLdpEntityAdminStatus object, if a session has been initiated with a Peer, changing objects in this table will wreak havoc with the session and interrupt traffic. To repeat again: the recommended procedure is to set the mplsLdpEntityAdminStatus to down, thereby explicitly causing a session to be torn down. Then, change objects in this entry, then set the mplsLdpEntityAdminStatus to enable which enables a new session to be initiated. There must exist at least one entry in this table for every LDP Entity that has a generic label configured.")
_MplsLdpGenericConformance_ObjectIdentity = ObjectIdentity
mplsLdpGenericConformance = _MplsLdpGenericConformance_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2)
)
_MplsLdpGenericGroups_ObjectIdentity = ObjectIdentity
mplsLdpGenericGroups = _MplsLdpGenericGroups_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2, 1)
)
_MplsLdpGenericCompliances_ObjectIdentity = ObjectIdentity
mplsLdpGenericCompliances = _MplsLdpGenericCompliances_ObjectIdentity(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2, 2)
)

# Managed Objects groups

mplsLdpGenericGroup = ObjectGroup(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2, 1, 1)
)
mplsLdpGenericGroup.setObjects(
      *(("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericLabelSpace"),
        ("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericIfIndexOrZero"),
        ("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericLRStorageType"),
        ("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpEntityGenericLRRowStatus"))
)
if mibBuilder.loadTexts:
    mplsLdpGenericGroup.setStatus("current")
if mibBuilder.loadTexts:
    mplsLdpGenericGroup.setDescription("Objects that apply to all MPLS LDP implementations using Generic Labels as the Layer 2.")


# Notification objects


# Notifications groups


# Agent capabilities


# Module compliance

mplsLdpGenericModuleFullCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2, 2, 1)
)
mplsLdpGenericModuleFullCompliance.setObjects(
    ("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpGenericGroup")
)
if mibBuilder.loadTexts:
    mplsLdpGenericModuleFullCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpGenericModuleFullCompliance.setDescription("The Module is implemented with support for read-create and read-write. In other words, both monitoring and configuration are available when using this MODULE-COMPLIANCE.")

mplsLdpGenericModuleReadOnlyCompliance = ModuleCompliance(
    (1, 3, 6, 1, 2, 1, 10, 166, 7, 2, 2, 2)
)
mplsLdpGenericModuleReadOnlyCompliance.setObjects(
    ("MPLS-LDP-GENERIC-STD-MIB", "mplsLdpGenericGroup")
)
if mibBuilder.loadTexts:
    mplsLdpGenericModuleReadOnlyCompliance.setStatus(
        "current"
    )
if mibBuilder.loadTexts:
    mplsLdpGenericModuleReadOnlyCompliance.setDescription("The Module is implemented with support for read-only. In other words, only monitoring is available by implementing this MODULE-COMPLIANCE.")


# Export all MIB objects to the MIB builder

mibBuilder.exportSymbols(
    "MPLS-LDP-GENERIC-STD-MIB",
    **{"mplsLdpGenericStdMIB": mplsLdpGenericStdMIB,
       "mplsLdpGenericObjects": mplsLdpGenericObjects,
       "mplsLdpEntityGenericObjects": mplsLdpEntityGenericObjects,
       "mplsLdpEntityGenericLRTable": mplsLdpEntityGenericLRTable,
       "mplsLdpEntityGenericLREntry": mplsLdpEntityGenericLREntry,
       "mplsLdpEntityGenericLRMin": mplsLdpEntityGenericLRMin,
       "mplsLdpEntityGenericLRMax": mplsLdpEntityGenericLRMax,
       "mplsLdpEntityGenericLabelSpace": mplsLdpEntityGenericLabelSpace,
       "mplsLdpEntityGenericIfIndexOrZero": mplsLdpEntityGenericIfIndexOrZero,
       "mplsLdpEntityGenericLRStorageType": mplsLdpEntityGenericLRStorageType,
       "mplsLdpEntityGenericLRRowStatus": mplsLdpEntityGenericLRRowStatus,
       "mplsLdpGenericConformance": mplsLdpGenericConformance,
       "mplsLdpGenericGroups": mplsLdpGenericGroups,
       "mplsLdpGenericGroup": mplsLdpGenericGroup,
       "mplsLdpGenericCompliances": mplsLdpGenericCompliances,
       "mplsLdpGenericModuleFullCompliance": mplsLdpGenericModuleFullCompliance,
       "mplsLdpGenericModuleReadOnlyCompliance": mplsLdpGenericModuleReadOnlyCompliance}
)
